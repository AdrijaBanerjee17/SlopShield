# SlopShield — AI Slop Detector

> **Detect the Noise. Discover the Real.**

SlopShield is a modern, modular Streamlit web application designed to inspect writing quality and help distinguish thoughtful content from low-effort, repetitive AI slop.

This repository currently contains **Stage 1 (Frontend UI Only)** — no machine learning detection model is connected yet, and no fabricated scores or mock verdicts are generated.

---

## Features (Stage 1)

- **Unified Design System**: Deep midnight-navy atmosphere with electric blue, cyan, and violet lighting, frosted glassmorphism, responsive breakpoints, and shared design tokens (`styles/design_system.py` and `styles/theme.py`).
- **Top Navigation Bar & Footer**: Consistent navigation across `Home`, `Text Analyzer`, and `About`, with a primary `Analyse Text →` CTA and shared footer.
- **Homepage**: Branded hero section with bespoke 3D AI portal artwork, elevated 3-card core capabilities showcase, narrative split section, 3-step workflow, and closing CTA.
- **Text Analyzer Workspace**: Large text editor with deterministic live **Words**, **Characters**, **No Spaces**, and **Paragraphs** counters, empty-input validation, **Clear** action, and dedicated **AI Probability** & **Slop Indicators** empty/pending-ML states.
- **About Page**: Mission overview, side-by-side comparison of **AI-Generated Content** vs. **AI Slop**, phased roadmap, and architecture tree.

---

## Tech Stack

- **Python** 3.10+ (tested on Python 3.13.7)
- **Streamlit** 1.40+ (tested on Streamlit 1.52.2)
- Custom CSS + inline SVG + cached base64 3D visual assets

---

## Project Structure

```text
SlopShield/
├── app.py                     # Entry point & page routing
├── requirements.txt           # Python dependencies
├── README.md                  # Setup & launch instructions
├── .gitignore                 # Ignore cache & local env files
├── .streamlit/config.toml     # Native dark theme defaults
├── assets/                    # Bespoke 3D AI visual assets
├── styles/
│   ├── design_system.py       # Shared color, font & radius tokens
│   └── theme.py               # Global CSS & safe HTML renderer
├── components/
│   ├── navbar.py              # Unified top navigation bar
│   ├── hero.py                # Consistent interior hero banner
│   ├── analysis_panel.py      # AI probability & slop indicator states
│   └── footer.py              # Shared modern footer
├── pages_ui/
│   ├── dashboard.py           # Flagship Homepage
│   ├── analyzer.py            # Text Analyzer workspace
│   └── about.py               # Mission & AI content vs. AI slop
└── utils/
    ├── assets.py              # Cached base64 image loader
    └── text_metrics.py        # Real word, char & paragraph counts
```

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/AdrijaBanerjee17/SlopShield.git
cd SlopShield
```

### 2. Create a Virtual Environment (Recommended)

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the Application

```bash
python -m streamlit run app.py
```

The app will open automatically at **http://localhost:8501**. Press `Ctrl + C` in the terminal to stop the server.

> **Note on live counters:** In Streamlit, text area updates sync when you press `Ctrl + Enter`, click outside the input box, or click **Analyse Text**.

---

## Stage 2 — ML Detection Engine (Dataset + Model)

SlopShield Stage 2 connects a real, trained text classifier to the frontend. All ML code lives under `ml/` and is **completely separate from the Streamlit UI** (`app.py`, `components/`, `pages_ui/`, `styles/`). No existing UI file was modified or deleted, and the design system is untouched.

### 1. Dataset source & licence (genuine, public)

- **Dataset:** Human ChatGPT Comparison Corpus (**HC3**)
- **Author:** Hello-SimpleAI (researchers from 6 universities/companies)
- **Home:** https://github.com/Hello-SimpleAI/chatgpt-comparison-detection
- **Data files:** https://huggingface.co/datasets/Hello-SimpleAI/HC3
- **Paper:** Guo et al., "How Close is ChatGPT to Human Experts? Comparison Corpus, Evaluation, and Detection," arXiv:2301.07597
- **Licence:** CC-BY-SA 4.0 (per the HuggingFace dataset card; if any source dataset carries a stricter licence, the corpus follows the stricter one — see the repo's "Dataset Copyright" note)
- **Content:** human-written vs. ChatGPT-generated answers to questions across English domains (finance, medicine, open_qa, reddit_eli5). ~83.7k answer rows loaded; ~77.7k after cleaning across ~22.6k unique questions.

The four English domain JSONL files were downloaded directly from HuggingFace (`finance.jsonl`, `medicine.jsonl`, `open_qa.jsonl`, `reddit_eli5.jsonl`) into `ml_dataset_tmp/`. Raw downloads are **not** committed (see `.gitignore` additions).

### 2. Data cleaning, balance & leakage prevention (`ml/data.py`)

- **Missing values:** rows with blank/missing `text`, `label`, or `question` are dropped.
- **Duplicates:** exact duplicate answer texts removed (6,029 removed).
- **Text cleaning:** whitespace normalisation (`" ".join(text.split())`), lowercasing handled by the TF-IDF vectoriser.
- **Class balance (actual, not fabricated):** after cleaning the full set is ~67% human-written / ~33% AI-generated. The imbalance is real and is handled in training via `class_weight="balanced"` (Logistic Regression / Linear SVM) and class priors (Naive Bayes); evaluation reports per-class metrics and macro-averages.
- **Data-leakage guard:** every answer is keyed to its source `question`. Splits are performed **at the question level**, so all answers to a given question land in exactly one split — no question appears in more than one of train / validation / test. Verified overlap = 0 for all split pairs.

Split (70/15/15), stratified implicitly because every question contributes both a human and an AI answer:

| Split | Rows | Human | AI | AI share |
|-------|------|-------|----|----------|
| Train | 54,360 | 36,620 | 17,740 | 32.6% |
| Val | 11,693 | 7,852 | 3,841 | 32.8% |
| Test | 11,665 | 7,843 | 3,822 | 32.8% |

Cleaned splits are saved to `ml/data/processed/{train,val,test}.csv`.


---

## Roadmap

- [x] **Stage 1 — Frontend Experience**: Unified design system, bespoke visuals, navigation, Homepage, Text Analyzer workspace, About page, and honest empty states.
- [ ] **Stage 2 — ML Detection Engine**: Connect trained NLP/ML models to power real AI probability gauges and slop indicator breakdowns.
- [ ] **Stage 3 — History & Reports**: Optional session comparisons and exportable reports.

---

### 3. Models compared (`ml/train.py`)

All models use the same TF-IDF vectoriser (`stop_words="english"`, `ngram_range=(1,2)`, `min_df=2`, `max_df=0.95`, `max_features=60,000`, `sublinear_tf=True`):

1. **TF-IDF + Logistic Regression** (`class_weight="balanced"`, `solver="liblinear"`)
2. **TF-IDF + Linear SVM** (`LinearSVC`, `class_weight="balanced"`)
3. **TF-IDF + Multinomial Naive Bayes** (`alpha=1.0`)

### 4. Actual evaluation results (not fabricated)

**Validation set comparison:**

| Model | Accuracy | Prec (H) | Rec (H) | F1 (H) | Prec (AI) | Rec (AI) | F1 (AI) | F1 macro | ROC-AUC |
|-------|----------|----------|---------|--------|-----------|----------|---------|----------|---------|
| Logistic Regression | 0.9584 | 0.9735 | 0.9643 | 0.9689 | 0.9285 | 0.9464 | 0.9373 | 0.9531 | 0.9920 |
| **Linear SVM** | **0.9669** | **0.9764** | **0.9743** | **0.9753** | **0.9476** | **0.9518** | **0.9497** | **0.9625** | **0.9945** |
| Multinomial NB | 0.8890 | 0.8659 | 0.9876 | 0.9228 | 0.9646 | 0.6873 | 0.8027 | 0.8627 | 0.9666 |

H = human-written (class 0), AI = AI-generated (class 1, positive class).
Validation confusion matrices (rows = true [H, AI], cols = predicted [H, AI]):
- Logistic Regression: `[[7572, 280], [206, 3635]]`
- Linear SVM: `[[7650, 202], [185, 3656]]`
- Multinomial NB: `[[7755, 97], [1201, 2640]]`

**Best model: Linear SVM** (selected on validation macro F1 = 0.9625).

**Linear SVM on held-out test set:**

| Metric | Value |
|--------|-------|
| Accuracy | 0.9674 |
| Precision (human) | 0.9765 |
| Recall (human) | 0.9750 |
| F1 (human) | 0.9758 |
| Precision (AI) | 0.9489 |
| Recall (AI) | 0.9519 |
| F1 (AI) | 0.9504 |
| Precision macro | 0.9627 |
| Recall macro | 0.9634 |
| F1 macro | 0.9631 |
| ROC-AUC | 0.9951 |
| Confusion matrix (true [H,AI] × pred [H,AI]) | `[[7647, 196], [184, 3638]]` |

### 5. Artifacts saved (`ml/models/`)

- `vectorizer.joblib` — fitted TF-IDF vectoriser
- `best_model.joblib` — trained Linear SVM classifier

Both serialised with `joblib`.

### 6. Reusable prediction & preprocessing (`ml/predict.py`)

- `load_artifacts()` — load vectorizer + best model (cached in memory)
- `preprocess_text(text)` — whitespace-normalisation matching training
- `predict(text)` — returns `Prediction(label, label_name, confidence, ai_probability, model)`; raises `ValueError` on empty/blank input
- `predict_batch(texts)` — batch inference; empty entries yield `None`

Verified behaviours: model loading from disk, single-text inference, empty-input handling (raises/returns gracefully), and long/repetitive-text inference.

### 7. Limitations

- **Single generator, single vintage:** HC3 contains ChatGPT outputs only (2022/2023 vintage). Performance on newer models (GPT-4, Claude, etc.) or paraphrased/AI-human hybrid text is untested and likely lower.
- **Domain scope:** English Q&A domains (finance, medicine, open_qa, reddit_eli5). General web copy, emails, creative writing, code, and non-English text are out of distribution.
- **Class imbalance:** ~2:1 human-to-AI ratio; metrics are reported per-class and macro-averaged to avoid accuracy illusion, but recall for the minority AI class remains the harder operating point.
- **Answer-only signal:** the model classifies the answer text alone; the source question is used only for leakage-safe splitting, not as input.
- **Not a plagiarism detector:** this estimates likelihood of AI generation, not originality or factual correctness.
- **Binary only:** produces human vs. AI label, not a multi-way "slop vs. quality" score (linguistic slop indicators remain a planned Stage 3 feature).

### 8. Training instructions

1. Create/activate a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1        # Windows
   pip install -r requirements.txt
   ```
2. Download the raw HC3 English domain files:
   ```bash
   python ml_dataset_tmp/download.py
   ```
   (writes `finance.jsonl`, `medicine.jsonl`, `open_qa.jsonl`, `reddit_eli5.jsonl` to `ml_dataset_tmp/`)
3. Build cleaned train/val/test splits:
   ```bash
   python ml/data.py
   ```
   (saves CSVs to `ml/data/processed/` and prints the dataset report)
4. Train, compare, select and save the best model:
   ```bash
   python ml/train.py
   ```
   (prints validation comparison + test-set metrics; saves `ml/models/vectorizer.joblib` and `ml/models/best_model.joblib`)
5. Smoke-test inference:
   ```bash
   python ml/predict.py
   ```

### 9. Running the app

The Streamlit UI is unchanged from Stage 1:
```bash
python -m streamlit run app.py
```
### 9. Running the app

The Streamlit UI is unchanged from Stage 1, with the analyzer now live:

```bash
python -m streamlit run app.py
```

Open **Text Analyzer**, paste a draft, and click **Analyse Text** to see:
- AI-authorship estimate (from the saved Stage 2 model) with confidence
- Slop Score (0–100) with four explainable indicators
- Text statistics, sentence-level insights, and improvement suggestions

---

## Stage 3 — Slop Analyzer & Full Integration

SlopShield Stage 3 connects the trained AI-detection model and a new independent
writing-quality slop analyzer to the Text Analyzer UI. AI authorship detection is
kept **strictly separate** from writing-quality analysis: AI-generated text is
never treated as automatically low quality, and high-quality human text can still
register slop signals.

### New ML code (under `ml/`, no model retraining)

- **`ml/slop_analyzer.py`** — rule-based NLP slop analyzer (no ML model loaded or trained). Detects:
  - *Repetitive Phrasing* — repeated bigrams/trigrams and sentence openers
  - *Generic Filler Density* — formulaic transitions and hollow expressions
  - *Structural Uniformity* — even sentence length / flat rhythm
  - *Voice Originality* — vocabulary diversity (type–token ratio) and low-information (stopword) share
- **`ml/predict.py`** — unchanged Stage 2 AI-authorship inference (TF-IDF + Linear SVM, saved with joblib)

### Slop Score (0–100)

A weighted average of the four indicators (Repetition 25%, Generic Filler 25%, Structural Uniformity 20%, Voice Originality 30%), with per-indicator levels (Low / Moderate / High), details, concrete suggestions, sentence-level insights, and text statistics. Every value is derived from the input text; nothing is fabricated.

### Integration (`pages_ui/analyzer.py`, `components/analysis_panel.py`)

- Clicking **Analyse Text** runs both analyzers and displays:
  - AI Probability gauge + label + confidence (authorship signal only)
  - Slop Score gauge + level (writing-quality signal only)
  - Four slop indicators with mini progress bars
  - Text statistics (words, characters, paragraphs, sentences, TTR, stopword share)
  - Sentence-level insights (flagged sentences + reasons)
  - Improvement suggestions
  - An "Authorship ≠ Quality" note
- Handles empty input, short text (reliability notice), long text, and model-loading errors gracefully.
- Existing design, navigation, and features are preserved; no UI file was deleted.

### Automated tests (under `tests/`)

Run with the standard library (no new dependencies):

```bash
python -m unittest discover -s tests
```

- `test_slop_analyzer.py` — score bounds, indicator structure, empty/short text, repetitive vs. diverse text
- `test_ai_detector.py` — artifact loading, prediction bounds, empty-input handling
- `test_integration.py` — AI/slop independence, result shapes

### Limitations

- Slop detection is heuristic/rule-based, not a learned quality model; treat scores as signals, not verdicts.
- AI detector trained on HC3 (ChatGPT, 2022/2023 vintage, English Q&A domains); generalization to newer models or other domains is untested.
- Short texts produce less reliable signals and are flagged in the UI.

---


