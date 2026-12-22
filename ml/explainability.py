"""Explainability for the saved Stage 2 model.

Extracts feature importance from the trained Linear SVM + TF-IDF pipeline
stored in ``ml/models/`` (it does NOT retrain or modify anything).

For a LinearSVC model, each TF-IDF feature has a coefficient in
``model.coef_``. The contribution of a feature to a given text's score is
approximately ``coef[feature] * tfidf_value[feature]``. Features with large
positive contributions push the prediction toward "AI-generated"; features
with large negative contributions push it toward "human-written".

This module provides:
    * global_top_features()   — most influential features overall
    * explain_text(text)      — per-text top contributing features

All ML code lives under ``ml/`` and is independent of the Streamlit UI.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.base import BaseEstimator

ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = ROOT / "ml" / "models"
VECTORIZER_PATH = MODEL_DIR / "vectorizer.joblib"
MODEL_PATH = MODEL_DIR / "best_model.joblib"

LABEL_HUMAN = 0
LABEL_AI = 1


class _Artifacts:
    """Cached vectorizer + model, loaded once from disk."""

    vectorizer: Optional[TfidfVectorizer] = None
    model: Optional[BaseEstimator] = None


_artifacts = _Artifacts()


@dataclass
class FeatureContribution:
    """A single feature's contribution to a text's AI-score."""
    feature: str
    coef: float        # model coefficient for the feature
    tfidf: float       # TF-IDF value of the feature in the text
    contribution: float  # coef * tfidf (positive -> AI, negative -> human)


@dataclass
class Explanation:
    """Explainability output for a single text."""
    text: str
    ai_score: float        # model's AI-class score in [0, 1]
    prediction: int        # 0 = human, 1 = AI
    top_ai_features: List[FeatureContribution]   # pushes toward AI
    top_human_features: List[FeatureContribution]  # pushes toward human
    global_top_ai: List[Tuple[str, float]]       # (feature, coef) overall
    global_top_human: List[Tuple[str, float]]


def load_artifacts(model_dir: Path = MODEL_DIR):
    """Load the saved TF-IDF vectoriser and best model from disk (cached)."""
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


def _ai_score(model: BaseEstimator, X) -> float:
    """Uncalibrated AI-class score in [0, 1] for a single sample.

    LinearSVC exposes only ``decision_function`` (unbounded decision margin),
    which we squash with a sigmoid. The result is a model score, NOT a
    calibrated probability.
    """
    if hasattr(model, "predict_proba"):
        return float(model.predict_proba(X)[:, LABEL_AI][0])
    decision = float(model.decision_function(X)[0])
    return 1.0 / (1.0 + np.exp(-decision))


def _feature_contributions(
    vectorizer: TfidfVectorizer,
    model: BaseEstimator,
    text: str,
    top_k: int = 8,
) -> Tuple[List[FeatureContribution], List[FeatureContribution]]:
    """Return top AI-pushing and top human-pushing features for one text."""
    if not hasattr(model, "coef_"):
        return [], []

    feature_names = np.asarray(vectorizer.get_feature_names_out())
    coefs = model.coef_.ravel()  # shape (n_features,)

    X = vectorizer.transform([text])
    if not X.nnz:
        return [], []

    # contribution = coef * tfidf_value for each non-zero feature
    indices = X.indices
    values = X.data
    contribs = coefs[indices] * values

    feats = []
    for idx, val, contrib in zip(indices, values, contribs):
        feats.append(
            FeatureContribution(
                feature=str(feature_names[idx]),
                coef=float(coefs[idx]),
                tfidf=float(val),
                contribution=float(contrib),
            )
        )

    feats.sort(key=lambda f: f.contribution, reverse=True)
    top_ai = [f for f in feats if f.coef > 0][:top_k]
    top_human = [f for f in feats if f.coef < 0][:top_k]
    top_human.sort(key=lambda f: f.contribution)
    return top_ai, top_human


def _global_top_features(
    vectorizer: TfidfVectorizer,
    model: BaseEstimator,
    top_k: int = 10,
) -> Tuple[List[Tuple[str, float]], List[Tuple[str, float]]]:
    """Return the globally most AI-pushing and human-pushing features."""
    if not hasattr(model, "coef_"):
        return [], []

    feature_names = np.asarray(vectorizer.get_feature_names_out())
    coefs = model.coef_.ravel()

    order = np.argsort(coefs)  # ascending: most negative (human) first
    top_human_idx = order[:top_k]
    top_ai_idx = order[-top_k:][::-1]  # descending: most positive (AI) first

    top_ai = [
        (str(feature_names[i]), float(coefs[i])) for i in top_ai_idx
    ]
    top_human = [
        (str(feature_names[i]), float(coefs[i])) for i in top_human_idx
    ]
    return top_ai, top_human


def explain_text(
    text: str,
    model_dir: Path = MODEL_DIR,
    top_k: int = 8,
) -> Explanation:
    """Explain a single text prediction.

    Returns an Explanation dataclass with per-text feature contributions and
    global top features. Raises ValueError on empty/blank input.
    """
    vectorizer, model = load_artifacts(model_dir)

    cleaned = " ".join(str(text).split())
    if not cleaned:
        raise ValueError("Empty input: please provide non-blank text.")

    X = vectorizer.transform([cleaned])
    ai_score = _ai_score(model, X)
    prediction = int(model.predict(X)[0])

    top_ai, top_human = _feature_contributions(
        vectorizer, model, cleaned, top_k=top_k
    )
    global_top_ai, global_top_human = _global_top_features(
        vectorizer, model, top_k=10
    )

    return Explanation(
        text=cleaned,
        ai_score=float(ai_score),
        prediction=prediction,
        top_ai_features=top_ai,
        top_human_features=top_human,
        global_top_ai=global_top_ai,
        global_top_human=global_top_human,
    )
