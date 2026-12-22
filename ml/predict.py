"""Reusable inference helpers for SlopShield Stage 2 ML model.

Provides:
    * load_artifacts()        - load the saved TF-IDF vectorizer + best model
    * preprocess_text(text)   - cleaning used at training time (whitespace normalisation)
    * predict(text)           - single-text inference: label + confidence
    * predict_batch(texts)    - batch inference

These functions are independent of the Streamlit UI and live entirely under ml/.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.base import BaseEstimator
ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = ROOT / "ml" / "models"
VECTORIZER_PATH = MODEL_DIR / "vectorizer.joblib"
MODEL_PATH = MODEL_DIR / "best_model.joblib"

LABEL_HUMAN = 0
LABEL_AI = 1
LABEL_NAMES = {LABEL_HUMAN: "human-written", LABEL_AI: "AI-generated"}


@dataclass
class Prediction:
    label: int               # 0 = human-written, 1 = AI-generated
    label_name: str
    confidence: float        # confidence for the predicted class, derived from the uncalibrated AI score (below)
    ai_score: float          # uncalibrated AI-class score in [0, 1]; sigmoid-squashed LinearSVC
                             # decision margin — NOT a calibrated probability
    model: str               # name of the model used


class _Artifacts:
    """Cached vectorizer + model."""
    vectorizer: Optional[TfidfVectorizer] = None
    model: Optional[BaseEstimator] = None


_artifacts = _Artifacts()


def load_artifacts(model_dir: Path = MODEL_DIR) -> Tuple[TfidfVectorizer, BaseEstimator]:
    """Load the TF-IDF vectorizer and best model from disk (cached in memory)."""
    if _artifacts.vectorizer is None or _artifacts.model is None:
        vec_path = Path(model_dir) / "vectorizer.joblib"
        mdl_path = Path(model_dir) / "best_model.joblib"
        if not vec_path.is_file():
            raise FileNotFoundError(f"Vectorizer not found: {vec_path}")
        if not mdl_path.is_file():
            raise FileNotFoundError(f"Model not found: {mdl_path}")
        _artifacts.vectorizer = joblib.load(vec_path)
        _artifacts.model = joblib.load(mdl_path)
    return _artifacts.vectorizer, _artifacts.model


def preprocess_text(text: str) -> str:
    """Normalise whitespace and strip surrounding whitespace.

    Mirrors the cleaning applied during training (ml/data.py) so inference
    sees the same representation the model was fit on.
    """
    if text is None:
        return ""
    return " ".join(str(text).split())


def _ai_score(model, X) -> float:
    """Return an uncalibrated AI-class score in [0, 1].

    LogisticRegression / MultinomialNB expose predict_proba (calibrated
    probabilities to varying degrees). LinearSVC exposes only
    decision_function (unbounded decision margin), which we squash with a
    sigmoid so callers get a consistent 0-to-1 value. That value is a model
    score, NOT a calibrated probability — it should be described as an
    AI-authorship estimate/score, never as a probability.
    """
    if hasattr(model, "predict_proba"):
        return float(model.predict_proba(X)[:, LABEL_AI][0])
    decision = float(model.decision_function(X)[0])
    # Sigmoid squash to [0, 1]
    import math
    return 1.0 / (1.0 + math.exp(-decision))


def predict(text: str,
            model_dir: Path = MODEL_DIR) -> Prediction:
    """Predict whether a single text is human-written or AI-generated.

    Returns a Prediction dataclass. Raises ValueError on empty/blank input so
    callers (e.g. the Streamlit UI) can show a clear empty-input message.
    """
    vectorizer, model = load_artifacts(model_dir)

    cleaned = preprocess_text(text)
    if not cleaned:
        raise ValueError("Empty input: please provide non-blank text.")

    X = vectorizer.transform([cleaned])
    y_pred = int(model.predict(X)[0])
    ai_score = _ai_score(model, X)
    confidence = ai_score if y_pred == LABEL_AI else (1.0 - ai_score)

    return Prediction(
        label=y_pred,
        label_name=LABEL_NAMES[y_pred],
        confidence=float(confidence),
        ai_score=float(ai_score),
        model=type(model).__name__,
    )


def predict_batch(texts: Sequence[str],
                  model_dir: Path = MODEL_DIR) -> List[Optional[Prediction]]:
    """Predict for a sequence of texts.

    Empty/blank texts yield None in the corresponding position so callers can
    decide how to handle them (skip, warn, etc.).
    """
    vectorizer, model = load_artifacts(model_dir)
    results: List[Optional[Prediction]] = []
    for text in texts:
        try:
            results.append(predict(text, model_dir))
        except ValueError:
            results.append(None)
    return results


def explain_prediction(text: str,
                       model_dir: Path = MODEL_DIR,
                       top_k: int = 8):
    """Explain a single text prediction using feature contributions.

    Wraps ml/explainability.explain_text and returns the same Explanation
    dataclass, so callers get per-text top AI-pushing and human-pushing
    features plus global top features from the trained model.

    Raises ValueError on empty/blank input.
    """
    from ml.explainability import explain_text as _explain_text
    return _explain_text(text, model_dir=model_dir, top_k=top_k)


def reliability_flags(text: str) -> dict:
    """Assess reliability factors for a text before prediction.

    Returns a dict with flags and messages. Callers can use this to surface
    appropriate cautions without blocking inference.
    """
    tokens = str(text).split()
    n_words = len(tokens)
    n_chars = len(str(text))

    flags = []
    messages = []

    if n_words == 0:
        flags.append("empty")
        messages.append("No text provided — prediction not possible.")
        return {
            "reliable": False,
            "flags": flags,
            "messages": messages,
            "n_words": n_words,
            "n_chars": n_chars,
        }

    if n_words < 10:
        flags.append("short_text")
        messages.append(
            f"Short text ({n_words} word(s)) — AI-authorship and slop signals "
            "may be less reliable."
        )

    if n_words > 500:
        flags.append("long_text")
        messages.append(
            f"Long text ({n_words} word(s)) — only the first portion may be "
            "represented by the fixed-length TF-IDF vector."
        )

    # Repetition heuristic: high filler density may reduce reliability.
    filler = {
        "very", "really", "quite", "rather", "pretty", "somewhat", "fairly",
        "extremely", "incredibly", "absolutely", "totally", "completely",
        "basically", "essentially", "literally", "actually", "just",
        "simply", "merely", "only",
    }
    low = [t.lower() for t in tokens]
    filler_count = sum(1 for t in low if t in filler)
    filler_ratio = filler_count / n_words if n_words else 0.0
    if filler_ratio > 0.25:
        flags.append("high_filler")
        messages.append(
            "High filler-word density — result should be treated as indicative."
        )

    reliable = not (
        "empty" in flags or "short_text" in flags
    )

    return {
        "reliable": reliable,
        "flags": flags,
        "messages": messages,
        "n_words": n_words,
        "n_chars": n_chars,
        "filler_ratio": round(filler_ratio, 3),
    }


if __name__ == "__main__":
    import sys

    samples = [
        "The quick brown fox jumps over the lazy dog.",
        "It is not recommended to use Primolut N during pregnancy, as it can "
        "cause harm to the developing baby.",
        "",  # empty input -> should be handled gracefully
        "In conclusion, it is important to note that numerous studies have "
        "shown that the aforementioned topic is of significant relevance in "
        "today's contemporary society. Furthermore, additionally, moreover, "
        "additionally, it is crucial to highlight that various researchers "
        "have indicated that this matter deserves further attention.",
    ]  # long-ish / repetitive text included

    print("=" * 62)
    print("SlopShield Stage 2 — Inference smoke test")
    print("=" * 62)
    try:
        for i, s in enumerate(samples, start=1):
            print(f"\nSample {i}: {s[:70]}{'...' if len(s) > 70 else ''}")
            try:
                p = predict(s)
                print(f"  -> {p.label_name} | confidence={p.confidence:.3f} | "
                      f"ai_score={p.ai_score:.3f} | model={p.model}")
            except ValueError as exc:
                print(f"  -> [handled] {exc}")
    except FileNotFoundError as exc:
        print("Artifacts not found. Run ml/train.py first.")
        print(exc)
        sys.exit(1)
