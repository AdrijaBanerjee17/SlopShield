"""Evaluation of the saved Stage 2 model on genuine held-out test data.

This module loads the *existing* TF-IDF vectoriser and Linear SVM model from
``ml/models/`` (it does NOT retrain or modify them) and evaluates them on the
held-out test split at ``ml/data/processed/test.csv``.

It computes accuracy, per-class and macro precision/recall/F1, ROC-AUC, the
confusion matrix, and lists false-positive / false-negative examples with their
model scores. All metrics are genuine — computed from real data, never
fabricated.

All ML code lives under ``ml/`` and is independent of the Streamlit UI.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List

import joblib
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.base import BaseEstimator
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_recall_fscore_support,
    roc_auc_score,
)

ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = ROOT / "ml" / "data" / "processed"
MODEL_DIR = ROOT / "ml" / "models"
VECTORIZER_PATH = MODEL_DIR / "vectorizer.joblib"
MODEL_PATH = MODEL_DIR / "best_model.joblib"

LABEL_HUMAN = 0   # human-written text
LABEL_AI = 1      # AI-generated text
LABEL_NAMES = {LABEL_HUMAN: "human-written", LABEL_AI: "AI-generated"}


@dataclass
class CaseExample:
    """A single misclassified example with its model score."""

    text: str
    true_label: int
    predicted_label: int
    ai_score: float  # model's AI-class score in [0, 1]


@dataclass
class EvaluationReport:
    """Full evaluation of the saved model on the test set."""

    accuracy: float
    precision_human: float
    recall_human: float
    f1_human: float
    precision_ai: float
    recall_ai: float
    f1_ai: float
    precision_macro: float
    recall_macro: float
    f1_macro: float
    roc_auc: float
    confusion_matrix: List[List[int]]
    false_positives: List[CaseExample]  # true human, predicted AI
    false_negatives: List[CaseExample]  # true AI, predicted human
    n_test: int
    n_human: int
    n_ai: int

    def to_dict(self) -> dict:
        return {
            "accuracy": round(self.accuracy, 4),
            "precision_human": round(self.precision_human, 4),
            "recall_human": round(self.recall_human, 4),
            "f1_human": round(self.f1_human, 4),
            "precision_ai": round(self.precision_ai, 4),
            "recall_ai": round(self.recall_ai, 4),
            "f1_ai": round(self.f1_ai, 4),
            "precision_macro": round(self.precision_macro, 4),
            "recall_macro": round(self.recall_macro, 4),
            "f1_macro": round(self.f1_macro, 4),
            "roc_auc": round(self.roc_auc, 4),
            "confusion_matrix": self.confusion_matrix,
            "n_test": self.n_test,
            "n_human": self.n_human,
            "n_ai": self.n_ai,
            "false_positives": [
                {
                    "text": c.text,
                    "true_label": LABEL_NAMES[c.true_label],
                    "predicted_label": LABEL_NAMES[c.predicted_label],
                    "ai_score": round(c.ai_score, 4),
                }
                for c in self.false_positives
            ],
            "false_negatives": [
                {
                    "text": c.text,
                    "true_label": LABEL_NAMES[c.true_label],
                    "predicted_label": LABEL_NAMES[c.predicted_label],
                    "ai_score": round(c.ai_score, 4),
                }
                for c in self.false_negatives
            ],
        }
def _ai_score(model: BaseEstimator, X) -> np.ndarray:
    """Classifier-agnostic AI-class scores in [0, 1].

    LinearSVC exposes ``decision_function`` (unbounded); we squash it with a
    sigmoid so callers get a consistent score. Models with ``predict_proba``
    use that directly. The LinearSVC score is a sigmoid-squashed decision
    margin — an uncalibrated estimate, NOT a calibrated probability.
    """
    if hasattr(model, "predict_proba"):
        return model.predict_proba(X)[:, LABEL_AI]
    decision = model.decision_function(X)
    return 1.0 / (1.0 + np.exp(-decision))


def load_artifacts(model_dir: Path = MODEL_DIR):
    """Load the saved TF-IDF vectoriser and best model from disk."""
    vec_path = Path(model_dir) / "vectorizer.joblib"
    mdl_path = Path(model_dir) / "best_model.joblib"
    if not vec_path.is_file():
        raise FileNotFoundError(f"Vectorizer not found: {vec_path}")
    if not mdl_path.is_file():
        raise FileNotFoundError(f"Model not found: {mdl_path}")
    vectorizer = joblib.load(vec_path)
    model = joblib.load(mdl_path)
    return vectorizer, model


def load_test_split(processed_dir: Path = PROCESSED_DIR):
    """Load the held-out test split."""
    test = pd.read_csv(processed_dir / "test.csv", encoding="utf-8")
    X = test["text"].astype(str)
    y = test["label"].astype(int)
    return X, y

def evaluate_on_test(
    model_dir: Path = MODEL_DIR,
    processed_dir: Path = PROCESSED_DIR,
    max_examples_per_class: int = 10,
) -> EvaluationReport:
    """Evaluate the saved model on the held-out test set.

    Returns an EvaluationReport with genuine metrics and misclassified examples.
    Does not retrain or modify any model artefact.
    """
    vectorizer, model = load_artifacts(model_dir)
    X_text, y = load_test_split(processed_dir)

    X_vec = vectorizer.transform(X_text)
    y_pred = model.predict(X_vec)
    ai_scores = _ai_score(model, X_vec)

    accuracy = float(accuracy_score(y, y_pred))
    precision, recall, f1, _ = precision_recall_fscore_support(
        y, y_pred, labels=[LABEL_HUMAN, LABEL_AI], average=None, zero_division=0
    )
    precision_macro, recall_macro, f1_macro, _ = precision_recall_fscore_support(
        y, y_pred, average="macro", zero_division=0
    )
    try:
        roc_auc = float(roc_auc_score(y, ai_scores))
    except ValueError:
        roc_auc = float("nan")

    cm = confusion_matrix(y, y_pred, labels=[LABEL_HUMAN, LABEL_AI])
    cm_list = cm.tolist()

    # Collect misclassified examples.
    false_positives: List[CaseExample] = []  # true H, pred AI
    false_negatives: List[CaseExample] = []  # true AI, pred H
    for text, true_l, pred_l, score in zip(X_text, y, y_pred, ai_scores):
        if true_l == LABEL_HUMAN and pred_l == LABEL_AI:
            if len(false_positives) < max_examples_per_class:
                false_positives.append(
                    CaseExample(text, int(true_l), int(pred_l), float(score))
                )
        elif true_l == LABEL_AI and pred_l == LABEL_HUMAN:
            if len(false_negatives) < max_examples_per_class:
                false_negatives.append(
                    CaseExample(text, int(true_l), int(pred_l), float(score))
                )

    n_human = int((y == LABEL_HUMAN).sum())
    n_ai = int((y == LABEL_AI).sum())

    return EvaluationReport(
        accuracy=accuracy,
        precision_human=float(precision[0]),
        recall_human=float(recall[0]),
        f1_human=float(f1[0]),
        precision_ai=float(precision[1]),
        recall_ai=float(recall[1]),
        f1_ai=float(f1[1]),
        precision_macro=float(precision_macro),
        recall_macro=float(recall_macro),
        f1_macro=float(f1_macro),
        roc_auc=roc_auc,
        confusion_matrix=cm_list,
        false_positives=false_positives,
        false_negatives=false_negatives,
        n_test=len(y),
        n_human=n_human,
        n_ai=n_ai,
    )


def print_report(report: EvaluationReport) -> None:
    """Pretty-print the evaluation report."""
    print("=" * 62)
    print("SlopShield Stage 4 — Evaluation on Held-Out Test Set")
    print("=" * 62)
    print(f"Test rows       : {report.n_test:,}  "
          f"(human={report.n_human:,}, AI={report.n_ai:,})")
    print("-" * 62)
    print(f"Accuracy        : {report.accuracy:.4f}")
    print(f"Precision macro : {report.precision_macro:.4f}")
    print(f"Recall macro    : {report.recall_macro:.4f}")
    print(f"F1 macro        : {report.f1_macro:.4f}")
    print(f"ROC-AUC         : {report.roc_auc:.4f}")
    print("-" * 62)
    print(f"Precision (H)   : {report.precision_human:.4f}")
    print(f"Recall (H)      : {report.recall_human:.4f}")
    print(f"F1 (H)          : {report.f1_human:.4f}")
    print(f"Precision (AI)  : {report.precision_ai:.4f}")
    print(f"Recall (AI)     : {report.recall_ai:.4f}")
    print(f"F1 (AI)         : {report.f1_ai:.4f}")
    print("-" * 62)
    print("Confusion matrix (rows=true [H, AI], cols=pred [H, AI]):")
    for row in report.confusion_matrix:
        print("  ", row)
    print("-" * 62)
    print(f"False positives (human→AI): {len(report.false_positives)}")
    for c in report.false_positives:
        print(f"  ai_score={c.ai_score:.3f} | {c.text[:90]}")
    print(f"False negatives (AI→human): {len(report.false_negatives)}")
    for c in report.false_negatives:
        print(f"  ai_score={c.ai_score:.3f} | {c.text[:90]}")
    print("=" * 62)


if __name__ == "__main__":
    report = evaluate_on_test()
    print_report(report)

