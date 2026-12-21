"""Model training, comparison and evaluation for SlopShield Stage 2.

Trains and compares three TF-IDF-based classifiers on the cleaned HC3 split:

    1. TF-IDF + Logistic Regression
    2. TF-IDF + Linear SVM (LinearSVC)
    3. TF-IDF + Multinomial Naive Bayes

Models are compared on the validation set using accuracy, precision, recall,
F1-score and ROC-AUC. The best model (validation macro F1) is re-evaluated on
the held-out test set and the trained vectorizer + best model are saved with
joblib under ml/models/.

All ML code lives under ml/ and is independent of the Streamlit UI.
"""

from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_recall_fscore_support,
    roc_auc_score,
)
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC

ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = ROOT / "ml" / "data" / "processed"
MODEL_DIR = ROOT / "ml" / "models"
VECTORIZER_PATH = MODEL_DIR / "vectorizer.joblib"
MODEL_PATH = MODEL_DIR / "best_model.joblib"

LABEL_HUMAN = 0
LABEL_AI = 1
POSITIVE_LABEL = LABEL_AI  # "AI-generated" is the positive class


def load_splits(processed_dir: Path = PROCESSED_DIR):
    train = pd.read_csv(processed_dir / "train.csv", encoding="utf-8")
    val = pd.read_csv(processed_dir / "val.csv", encoding="utf-8")
    test = pd.read_csv(processed_dir / "test.csv", encoding="utf-8")
    return train, val, test


def build_vectorizer() -> TfidfVectorizer:
    """TF-IDF vectoriser tuned for short-answer text classification."""
    return TfidfVectorizer(
        encoding="utf-8",
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2),
        min_df=2,
        max_df=0.95,
        max_features=60_000,
        sublinear_tf=True,
    )


def build_models():
    """Return the three candidate models."""
    return {
        "Logistic Regression": LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            solver="liblinear",
            random_state=42,
        ),
        "Linear SVM": LinearSVC(
            class_weight="balanced",
            max_iter=3000,
            random_state=42,
            dual="auto",
        ),
        "Multinomial Naive Bayes": MultinomialNB(alpha=1.0),
    }


def decision_scores(model, X):
    """Classifier-agnostic confidence scores for the positive (AI) class."""
    if hasattr(model, "predict_proba"):
        return model.predict_proba(X)[:, POSITIVE_LABEL]
    return model.decision_function(X)


def evaluate_model(model, X, y_true, label_name: str = "") -> dict:
    """Compute accuracy, precision, recall, F1, ROC-AUC and confusion matrix."""
    y_pred = model.predict(X)
    y_score = decision_scores(model, X)

    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true, y_pred, labels=[LABEL_HUMAN, LABEL_AI], average=None, zero_division=0
    )
    precision_macro, recall_macro, f1_macro, _ = precision_recall_fscore_support(
        y_true, y_pred, average="macro", zero_division=0
    )

    metrics = {
        "model": label_name,
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision_human": float(precision[0]),
        "recall_human": float(recall[0]),
        "f1_human": float(f1[0]),
        "precision_ai": float(precision[1]),
        "recall_ai": float(recall[1]),
        "f1_ai": float(f1[1]),
        "precision_macro": float(precision_macro),
        "recall_macro": float(recall_macro),
        "f1_macro": float(f1_macro),
    }

    try:
        metrics["roc_auc"] = float(roc_auc_score(y_true, y_score))
    except ValueError:
        metrics["roc_auc"] = float("nan")

    cm = confusion_matrix(y_true, y_pred, labels=[LABEL_HUMAN, LABEL_AI])
    metrics["confusion_matrix"] = cm
    return metrics


def print_metrics(metrics: dict) -> None:
    cm = metrics.pop("confusion_matrix")
    print(f"--- {metrics['model']} ---")
    print(f"  accuracy      : {metrics['accuracy']:.4f}")
    print(f"  precision (H) : {metrics['precision_human']:.4f}  "
          f"recall (H) : {metrics['recall_human']:.4f}  f1 (H) : {metrics['f1_human']:.4f}")
    print(f"  precision (AI): {metrics['precision_ai']:.4f}  "
          f"recall (AI) : {metrics['recall_ai']:.4f}  f1 (AI) : {metrics['f1_ai']:.4f}")
    print(f"  precision macro: {metrics['precision_macro']:.4f}  "
          f"recall macro: {metrics['recall_macro']:.4f}  f1 macro: {metrics['f1_macro']:.4f}")
    print(f"  ROC-AUC       : {metrics['roc_auc']:.4f}")
    print(f"  confusion matrix (rows=true [H,AI], cols=pred [H,AI]):")
    print(cm)
    metrics["confusion_matrix"] = cm


def train_and_select(random_state: int = 42):
    train, val, test = load_splits()

    X_train, y_train = train["text"].astype(str), train["label"].astype(int)
    X_val, y_val = val["text"].astype(str), val["label"].astype(int)
    X_test, y_test = test["text"].astype(str), test["label"].astype(int)

    vectorizer = build_vectorizer()
    X_train_vec = vectorizer.fit_transform(X_train)
    X_val_vec = vectorizer.transform(X_val)
    X_test_vec = vectorizer.transform(X_test)

    models = build_models()
    results = []

    print("=" * 62)
    print("SlopShield Stage 2 — Model Comparison (validation set)")
    print("=" * 62)
    for name, model in models.items():
        model.fit(X_train_vec, y_train)
        m = evaluate_model(model, X_val_vec, y_val, label_name=name)
        print_metrics(m)
        results.append(m)

    results_df = pd.DataFrame(results)
    # Select best by validation macro F1 (robust to class imbalance)
    best_row = results_df.loc[results_df["f1_macro"].idxmax()]
    best_name = best_row["model"]
    best_model = models[best_name]

    print("-" * 62)
    print(f"Best model (validation macro F1): {best_name}")
    print(f"  validation f1_macro = {best_row['f1_macro']:.4f}")
    print(f"  validation ROC-AUC  = {best_row['roc_auc']:.4f}")
    print("=" * 62)

    # Evaluate best model on held-out test set
    print("=" * 62)
    print("SlopShield Stage 2 — Best Model on Test Set")
    print("=" * 62)
    test_metrics = evaluate_model(best_model, X_test_vec, y_test, label_name=best_name)
    print_metrics(test_metrics)

    # Save vectorizer + best model
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(vectorizer, VECTORIZER_PATH)
    joblib.dump(best_model, MODEL_PATH)
    print(f"Saved vectorizer -> {VECTORIZER_PATH}")
    print(f"Saved best model  -> {MODEL_PATH}")

    return best_model, vectorizer, test_metrics, results_df


if __name__ == "__main__":
    train_and_select()

