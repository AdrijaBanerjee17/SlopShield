"""Dataset loading, cleaning, and leakage-safe splitting for SlopShield.

Loads the genuine Human ChatGPT Comparison Corpus (HC3) English domain files,
extracts human-written vs. ChatGPT-generated answers, cleans the text, removes
duplicates and missing values, inspects class balance, and splits the data into
train / validation / test sets.

Data-leakage guard: every sample is keyed to its source *question*, and splits
are performed at the question level so that no question (and therefore no
human/AI answer pair for that question) appears in more than one split.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import List, Sequence

import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "ml_dataset_tmp"
PROCESSED_DIR = ROOT / "ml" / "data" / "processed"

DOMAIN_FILES: List[str] = [
    "finance.jsonl",
    "medicine.jsonl",
    "open_qa.jsonl",
    "reddit_eli5.jsonl",
]

LABEL_HUMAN = 0   # human-written text
LABEL_AI = 1      # ChatGPT-generated text

LABEL_NAMES = {LABEL_HUMAN: "human", LABEL_AI: "ai"}


def load_raw(domain_files: Sequence[str] = DOMAIN_FILES,
             raw_dir: Path = RAW_DIR) -> pd.DataFrame:
    """Read HC3 jsonl domain files into a long-form DataFrame.

    Each row is one answer with columns:
        text      - the answer text (model input)
        label     - 0 = human, 1 = ai
        question  - source question (used for leakage-safe grouping)
        domain    - source domain (finance / medicine / open_qa / reddit_eli5)
        source    - "human" or "ai"
    """
    records: List[dict] = []
    for fname in domain_files:
        path = Path(raw_dir) / fname
        if not path.is_file():
            raise FileNotFoundError(
                f"Raw data file not found: {path}. "
                "Run the download step (ml_dataset_tmp/download.py) first."
            )
        domain = fname.replace(".jsonl", "")
        with open(path, "r", encoding="utf-8") as fh:
            for line_no, line in enumerate(fh, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(
                        f"Invalid JSON in {path}:{line_no}: {exc}"
                    ) from exc

                question = str(obj.get("question", "")).strip()

                for ans in obj.get("human_answers") or []:
                    if ans and str(ans).strip():
                        records.append({
                            "text": str(ans).strip(),
                            "label": LABEL_HUMAN,
                            "question": question,
                            "domain": domain,
                            "source": "human",
                        })

                for ans in obj.get("chatgpt_answers") or []:
                    if ans and str(ans).strip():
                        records.append({
                            "text": str(ans).strip(),
                            "label": LABEL_AI,
                            "question": question,
                            "domain": domain,
                            "source": "ai",
                        })

    if not records:
        raise ValueError("No records loaded from raw HC3 files.")

    return pd.DataFrame.from_records(records)


def clean_text(text: str) -> str:
    """Normalise whitespace and strip surrounding whitespace."""
    return " ".join(str(text).split())


def clean_dataset(df: pd.DataFrame):
    """Drop missing values, blank texts and exact duplicate texts."""
    df = df.copy()
    df = df.dropna(subset=["text", "label", "question"])
    df = df[df["text"].astype(str).str.strip().astype(bool)]
    df["text"] = df["text"].map(clean_text)
    before = len(df)
    df = df.drop_duplicates(subset=["text"], keep="first")
    removed_dupes = before - len(df)
    df = df.reset_index(drop=True)
    return df, removed_dupes

def split_dataset(df: pd.DataFrame,
                  train_size: float = 0.70,
                  val_size: float = 0.15,
                  test_size: float = 0.15,
                  random_state: int = 42):
    """Split into train / validation / test at the *question* level.

    All answers belonging to a given question are placed in a single split,
    preventing question-context leakage between train/val/test. Since every
    question contributes both a human and an AI answer, each split inherits
    both classes naturally.

    Returns (train_df, val_df, test_df).
    """
    total = train_size + val_size + test_size
    if abs(total - 1.0) > 1e-9:
        raise ValueError(f"Split sizes must sum to 1.0, got {total}")

    questions = df[["question"]].drop_duplicates()

    train_q, temp_q = train_test_split(
        questions,
        train_size=train_size,
        random_state=random_state,
        shuffle=True,
    )

    val_frac = val_size / (val_size + test_size)
    val_q, test_q = train_test_split(
        temp_q,
        train_size=val_frac,
        random_state=random_state,
        shuffle=True,
    )

    train_set = set(train_q["question"])
    val_set = set(val_q["question"])
    test_set = set(test_q["question"])

    train_df = df[df["question"].isin(train_set)].copy()
    val_df = df[df["question"].isin(val_set)].copy()
    test_df = df[df["question"].isin(test_set)].copy()

    assert not (train_set & val_set)
    assert not (train_set & test_set)
    assert not (val_set & test_set)

    for d in (train_df, val_df, test_df):
        d.reset_index(drop=True, inplace=True)

    return train_df, val_df, test_df


@dataclass
class SplitReport:
    raw_rows: int
    cleaned_rows: int
    removed_duplicates: int
    n_questions: int
    train: pd.DataFrame
    val: pd.DataFrame
    test: pd.DataFrame

    def class_counts(self, df: pd.DataFrame) -> dict:
        vc = df["label"].value_counts().to_dict()
        return {
            "human": int(vc.get(LABEL_HUMAN, 0)),
            "ai": int(vc.get(LABEL_AI, 0)),
            "total": int(len(df)),
        }

    def print_report(self) -> None:
        print("=" * 62)
        print("SlopShield Stage 2 — Dataset Report")
        print("=" * 62)
        print(f"Raw rows loaded       : {self.raw_rows:,}")
        print(f"Removed duplicates    : {self.removed_duplicates:,}")
        print(f"Cleaned rows          : {self.cleaned_rows:,}")
        print(f"Unique questions      : {self.n_questions:,}")
        print("-" * 62)
        for name, df in [("Train", self.train), ("Val", self.val), ("Test", self.test)]:
            c = self.class_counts(df)
            print(f"{name:5s} rows: {c['total']:,}  |  "
                  f"human={c['human']:,}  ai={c['ai']:,}  |  "
                  f"ai-share={c['ai']/c['total']:.3f}")
        qtrain = set(self.train["question"])
        qval = set(self.val["question"])
        qtest = set(self.test["question"])
        print("-" * 62)
        print("Leakage check (question overlap):")
        print("  train∩val :", len(qtrain & qval))
        print("  train∩test:", len(qtrain & qtest))
        print("  val∩test  :", len(qval & qtest))
        print("=" * 62)


def build_splits(domain_files: Sequence[str] = DOMAIN_FILES,
                 raw_dir: Path = RAW_DIR,
                 processed_dir: Path = PROCESSED_DIR,
                 random_state: int = 42,
                 save_csv: bool = True) -> SplitReport:
    """End-to-end: load, clean, split, optionally save CSVs."""
    raw_df = load_raw(domain_files, raw_dir)
    clean_df, removed_dupes = clean_dataset(raw_df)

    train_df, val_df, test_df = split_dataset(
        clean_df, random_state=random_state
    )

    report = SplitReport(
        raw_rows=len(raw_df),
        cleaned_rows=len(clean_df),
        removed_duplicates=removed_dupes,
        n_questions=clean_df["question"].nunique(),
        train=train_df,
        val=val_df,
        test=test_df,
    )

    if save_csv:
        processed_dir.mkdir(parents=True, exist_ok=True)
        train_df.to_csv(processed_dir / "train.csv", index=False, encoding="utf-8")
        val_df.to_csv(processed_dir / "val.csv", index=False, encoding="utf-8")
        test_df.to_csv(processed_dir / "test.csv", index=False, encoding="utf-8")
        print(f"Saved processed splits to {processed_dir}")

    report.print_report()
    return report


if __name__ == "__main__":
    build_splits()
