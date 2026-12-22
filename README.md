# SlopShield — AI Slop Detector

> **Detect the Noise. Discover the Real.**

SlopShield is a modern, modular Streamlit web application designed to inspect writing quality and help distinguish thoughtful content from low-effort, repetitive AI slop.

All five development stages are complete:

- **Stage 1 — Frontend Experience**: Unified design system, navigation, Homepage, Text Analyzer workspace, About page.
- **Stage 2 — Dataset & ML Detection**: Genuine HC3 dataset, TF-IDF + Logistic Regression / Linear SVM / Multinomial Naive Bayes compared, best model (Linear SVM) saved with `joblib`, real evaluation metrics.
- **Stage 3 — Slop Analysis Integration**: Independent rule-based slop analyzer, explainable Slop Score (0–100), integrated into the Text Analyzer UI alongside AI-authorship detection. AI authorship and writing quality are kept strictly separate — AI-generated text is never treated as automatically low quality.
- **Stage 4 — Evaluation, Explainability & Reliability**: Genuine held-out test-set evaluation with per-class metrics, ROC-AUC, confusion matrix, and false-positive/false-negative analysis; model-based explainability showing which text features influence AI-authorship predictions; reliability flags for empty, short, long, and high-filler text.
- **Stage 5 — Final Product Hardening & Release Readiness**: Application reliability testing across edge cases (empty, whitespace-only, long, Unicode, multiline input); prediction and explainability integrity verification; added automated Stage 5 reliability tests; improved explainability artifact-loading performance via in-memory caching; security and input-handling review; documentation updated.

No fabricated scores or mock verdicts are generated anywhere in the application.

---

## Features

- **Unified Design System**: Deep midnight-navy atmosphere with electric blue, cyan, and violet lighting, frosted glassmorphism, responsive breakpoints, and shared design tokens (`styles/design_system.py` and `styles/theme.py`).
- **Top Navigation Bar & Footer**: Consistent navigation across `Home`, `Text Analyzer`, and `About`, with a primary `Analyse Text` CTA and shared footer.
- **Homepage**: Branded hero section, bespoke 3D artwork, core capabilities showcase, narrative split section, 3-step workflow, closing CTA.
- **Text Analyzer Workspace**: Large text editor with deterministic live **Words**, **Characters**, **No Spaces**, **Paragraphs**, and **Sentences** counters; empty-input validation; short-text reliability notice; **Clear** action.
- **AI Authorship Detection** (Stage 2 model): Real likelihood estimate for human-written vs. AI-generated text, shown as an authorship signal only — never a quality verdict.
- **Explainability** (Stage 4): Model-based feature contributions showing which words push the AI-authorship score toward AI-generated or human-written, plus global top indicators from the trained TF-IDF + Linear SVM model.
- **Reliability** (Stage 4): Automatic flags for empty, short, long, and high-filler text, with user-visible notices so results are never over-interpreted.
- **Slop Analysis** (Stage 3): Explainable Slop Score (0–100) with four indicators (Repetitive Phrasing, Generic Filler Density, Structural Uniformity, Voice Originality), sentence-level insights, and improvement suggestions.
- **About Page**: Mission overview, AI-Generated Content vs. AI Slop comparison, phased roadmap, modular architecture.

---

## Tech Stack

- **Python** 3.10+ (tested on Python 3.13.7)
- **Streamlit** 1.40+ (tested on Streamlit 1.52.2)
- **scikit-learn** 1.5+ (TF-IDF vectoriser, Logistic Regression, Linear SVM, Multinomial Naive Bayes)
- **pandas** 2.0+ (data handling)
- **joblib** 1.3+ (model/vectoriser serialisation)
- **numpy** (numerical operations in slop analyzer)
- Custom CSS + inline SVG + cached base64 3D visual assets

---

## Project Structure

Actual files in the repository:

```text
SlopShield/
├── app.py                         # Entry point & page routing
├── requirements.txt               # Python dependencies
├── README.md                      # This file
├── .gitignore                     # Ignore cache, venv, raw downloads
├── .streamlit/config.toml         # Native dark theme defaults
├── assets/                        # Bespoke 3D AI visual assets (jpg)
│   ├── hero_ai_portal.jpg
│   ├── icon_ai_detect.jpg
│   ├── icon_clarity_signal.jpg
│   ├── icon_slop_shield.jpg
│   └── neural_text_prism.jpg
├── components/
│   ├── __init__.py
│   ├── navbar.py                  # Unified top navigation bar
│   ├── hero.py                    # Interior hero banner
│   ├── analysis_panel.py          # AI likelihood & slop score results panel
│   └── footer.py                  # Shared modern footer
├── ml/                            # Stage 2 & 3 ML code (separate from UI)
│   ├── __init__.py                # ML package marker
│   ├── data.py                    # HC3 loading, cleaning, leakage-safe split
│   ├── train.py                   # Model comparison, selection, test eval, save
│   ├── predict.py                 # Reusable inference (load_artifacts, predict)
│   └── slop_analyzer.py           # Rule-based slop analyzer (Stage 3)
│   ├── data/processed/            # Cleaned train/val/test splits (committed)
│   │   ├── train.csv
│   │   ├── val.csv
│   │   └── test.csv
│   └── models/                    # Saved artefacts (committed)
│       ├── vectorizer.joblib      # Fitted TF-IDF vectoriser
│       └── best_model.joblib      # Trained Linear SVM classifier
├── pages_ui/
│   ├── __init__.py
│   ├── dashboard.py               # Homepage
│   ├── analyzer.py                # Text Analyzer workspace (ML wired)
│   └── about.py                   # Mission, AI vs slop, roadmap
├── styles/
│   ├── __init__.py
│   ├── design_system.py           # Color, font & radius tokens
│   └── theme.py                   # Global CSS & safe HTML renderer
├── tests/                         # Automated tests (stdlib unittest)
│   ├── __init__.py
│   ├── test_slop_analyzer.py      # 8 tests
│   ├── test_ai_detector.py        # 5 tests
│   ├── test_integration.py        # 3 tests
│   ├── test_explainability.py     # 6 tests
│   ├── test_evaluation.py         # 6 tests
│   ├── test_stage4_integration.py # 6 tests
│   └── test_stage5_reliability.py # 23 tests (Stage 5)
└── utils/
    ├── __init__.py
    ├── assets.py                  # Cached base64 image loader
    └── text_metrics.py            # Real word, char & paragraph counts
```

Note: Raw HC3 downloads (`ml_dataset_tmp/`) are **not** committed — see `.gitignore`. The cleaned train/val/test CSVs and saved model artefacts under `ml/` **are** committed so the app runs without re-downloading or re-training.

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
- `predict(text)` — returns `Prediction(label, label_name, confidence, ai_score, model)`; `ai_score` is an uncalibrated estimate (sigmoid-squashed LinearSVC decision margin), not a calibrated probability; raises `ValueError` on empty/blank input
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

```bash
python -m streamlit run app.py
```

Open **Text Analyzer**, paste a draft, and click **Analyse Text** to see:
- AI-authorship estimate (from the saved Stage 2 model) with confidence
- Slop Score (0–100) with four explainable indicators
- Text statistics, sentence-level insights, and improvement suggestions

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
  - AI Likelihood Estimate gauge + label + confidence (authorship signal only)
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
- AI likelihood is an **estimate / model score**, not a calibrated probability (the LinearSVC model has no `predict_proba`; the value is a sigmoid-squashed decision score).

---

## Stage 4 — Evaluation, Explainability & Reliability

Stage 4 evaluates the saved Stage 2 model on genuine held-out test data, adds model-based explainability, and strengthens reliability handling. No model retraining is performed — all results come from the existing saved artefacts.

### 4.1 Test-Set Evaluation (`ml/evaluation.py`)

The saved Linear SVM model is evaluated on the held-out test split (`ml/data/processed/test.csv`, 11,665 rows: 7,843 human, 3,822 AI). All metrics are computed from real data — nothing is fabricated.

**Actual test-set results:**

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

**Confusion matrix** (rows=true [H, AI], cols=pred [H, AI]):

| | Pred Human | Pred AI |
|---|---|---|
| True Human | 7,647 | 196 |
| True AI | 184 | 3,638 |

**False positives** (human text flagged as AI): 10 examples, with model AI-scores ranging from ~0.51 to ~0.65 — these are borderline cases where human-written text uses formal or technical phrasing that overlaps with the training distribution of AI-generated answers.

**False negatives** (AI text flagged as human): 10 examples, with model AI-scores ranging from ~0.34 to ~0.49 — these are AI-generated answers that happen to use simpler, more direct phrasing.

Run the evaluation:

```bash
python ml/evaluation.py
```

### 4.2 Explainability (`ml/explainability.py`)

The trained Linear SVM model assigns a coefficient to every TF-IDF feature. Features with positive coefficients push the prediction toward "AI-generated"; features with negative coefficients push toward "human-written". For any input text, the contribution of each feature is `coefficient × TF-IDF value`.

The `explain_text()` function returns:
- **Top AI-pushing features** — words in the input that most strongly indicate AI-generated authorship
- **Top human-pushing features** — words that most strongly indicate human-written authorship
- **Global top indicators** — the most influential features across the entire trained model

Run the explainability smoke test:

```bash
python ml/explainability.py
```

### 4.3 Reliability (`ml/predict.py`)

The `reliability_flags()` function assesses input text before prediction and returns flags and user-visible messages:

| Condition | Flag | Message |
|-----------|------|---------|
| Empty input | `empty` | Prediction not possible; raises `ValueError` |
| < 10 words | `short_text` | Signals may be less reliable |
| > 500 words | `long_text` | Only the first portion is represented by the fixed-length TF-IDF vector |
| > 25% filler words | `high_filler` | Result should be treated as indicative |

These flags are displayed in the UI as reliability notices so results are never over-interpreted.

### 4.4 Limitations

- **Single generator, single vintage:** HC3 contains ChatGPT outputs only (2022/2023 vintage). Performance on newer models (GPT-4, Claude, etc.) or paraphrased/AI-human hybrid text is untested and likely lower.
- **Domain scope:** English Q&A domains (finance, medicine, open_qa, reddit_eli5). General web copy, emails, creative writing, code, and non-English text are out of distribution.
- **Class imbalance:** ~2:1 human-to-AI ratio; metrics are reported per-class and macro-averaged to avoid accuracy illusion, but recall for the minority AI class remains the harder operating point.
- **Answer-only signal:** The model classifies the answer text alone; the source question is used only for leakage-safe splitting, not as input.
- **Not a plagiarism detector:** This estimates likelihood of AI generation, not originality or factual correctness.
- **Binary only:** Produces human vs. AI label, not a multi-way "slop vs. quality" score.
- **Uncalibrated scores:** The LinearSVC model has no `predict_proba`; the AI score is a sigmoid-squashed decision value, presented as an estimate — not a calibrated probability. (See `ml/predict.py` — field `ai_score`.)
- **scikit-learn version mismatch:** the saved artefacts under `ml/models/` were serialised with scikit-learn **1.8.0**, while the runtime environment has scikit-learn **1.10.0**. Loading them emits `InconsistentVersionWarning`; the artefacts still load, predict, and evaluate correctly (test-set metrics above reproduce exactly as documented). Existing artefacts are **preserved as-is — no retraining was performed**. To remove the warning, the safe path is to retrain the identical pipeline (same TF-IDF settings, `LinearSVC` hyperparameters, question-level splits) on the committed processed data with scikit-learn 1.10.0 and re-save the artefacts — this changes the committed model bytes and may shift metrics slightly, so it requires explicit approval.

---

## Stage 5 — Final Product Hardening & Release Readiness

Stage 5 hardens the application for release without retraining models or
redesigning the UI. All existing Stage 1–4 functionality is preserved.

### 5.1 Application reliability

The complete text-analysis workflow was verified against edge-case input:

- **Empty input** — `predict()` raises `ValueError`; UI shows empty-state message.
- **Whitespace-only input** — `predict()` raises `ValueError`; treated as empty.
- **Short text (< 10 words)** — `reliability_flags()` returns `short_text` flag; UI shows reliability notice.
- **Long text (> 500 words)** — `reliability_flags()` returns `long_text` flag; prediction proceeds on available text.
- **High filler density (> 25% filler words)** — `reliability_flags()` returns `high_filler` flag; result treated as indicative.
- **Unicode / accented characters** — prediction and explainability run without crashing.
- **Multiline input** — handled correctly by counters and analyzers.
- **Malformed / empty batch entries** — `predict_batch()` returns `None` for blank entries, valid results for others.

All error paths are caught in the UI and rendered as graceful error boxes — no application crashes.

### 5.2 Prediction and explainability integrity

- Predictions use the **existing saved** `ml/models/best_model.joblib` (LinearSVC) and `vectorizer.joblib` — no retraining.
- `ai_score` is consistently documented as an **uncalibrated estimate** (sigmoid-squashed LinearSVC decision margin), never a calibrated probability.
- The `Prediction` dataclass field is `ai_score` (not `ai_probability`); all UI and test references updated.
- `explain_text()` returns real `coefficient × TF-IDF value` feature contributions from the saved model, consistent with the prediction label direction.
- Explainability artifact loading now uses in-memory caching (`ml/explainability.py`), avoiding repeated disk reads when `predict()` and `explain_text()` are called in the same analysis flow.

### 5.3 Automated tests

New test file `tests/test_stage5_reliability.py` (23 tests) covers:

- Edge cases: empty, whitespace-only, short, long, high-filler, Unicode, multiline input.
- `predict_batch` handling of empty entries.
- AI score bounds ([0, 1]) and field naming (`ai_score`, not `ai_probability`).
- Explainability consistency: score direction matches prediction label.
- Model artifacts: loadable, no `predict_proba`, has `decision_function`, type is `LinearSVC`.

Run all tests:

```bash
python -m pytest tests/ -q
```

### 5.4 Security and input handling

- User-submitted text is HTML-escaped before rendering (`html.escape`) in `components/analysis_panel.py`.
- No file uploads or user-supplied file paths are accepted — only image assets from the committed `assets/` directory are loaded via `get_image_data_uri()`.
- No secrets, API keys, or credentials are stored in the repository.
- No logging of user-submitted text.

### 5.5 Performance

- `ml/explainability.py` now caches the loaded vectorizer and model in memory, matching the pattern already used by `ml/predict.py`. This avoids re-reading `best_model.joblib` and `vectorizer.joblib` from disk on every `explain_text()` call.

### 5.6 Known limitations and outstanding warnings

- **scikit-learn version mismatch:** saved artefacts were serialised with scikit-learn 1.8.0; runtime has 1.10.0. Loading emits `InconsistentVersionWarning`. Artefacts are preserved as-is; no retraining performed.
- **Single generator, single vintage:** HC3 contains ChatGPT outputs only (2022/2023 vintage).
- **Domain scope:** English Q&A domains only; general web copy, code, and non-English text are out of distribution.
- **Not a plagiarism detector:** estimates AI-generation likelihood, not originality or factual correctness.

---

## Roadmap

- [x] **Stage 1 — Frontend Experience**: Unified design system, bespoke visuals, navigation, Homepage, Text Analyzer workspace, About page, and honest empty states.
- [x] **Stage 2 — Dataset & ML Detection**: Genuine HC3 dataset, cleaned and leakage-safe split; TF-IDF + Logistic Regression / Linear SVM / Multinomial Naive Bayes compared; best model (Linear SVM) saved with `joblib`; real metrics documented.
- [x] **Stage 3 — Slop Analysis Integration**: Independent slop analyzer, explainable Slop Score, integrated into Text Analyzer UI; automated tests; authorship ≠ quality principle.
- [x] **Stage 4 — Evaluation, Explainability & Reliability**: Genuine held-out test-set evaluation with per-class metrics, ROC-AUC, confusion matrix, false-positive/false-negative analysis; model-based explainability showing which text features influence AI-authorship predictions; reliability flags for empty, short, long, and high-filler text; automated tests.
- [x] **Stage 5 — Final Product Hardening & Release Readiness**: Edge-case reliability testing (empty, whitespace-only, long, Unicode, multiline); prediction and explainability integrity verification; added 23 Stage 5 automated tests; explainability artifact-loading cached in memory; security and input-handling review; documentation updated.

---

## Responsible Use

- **Dataset licence:** HC3 is released under **CC-BY-SA 4.0**. If any source dataset carries a stricter licence, the corpus follows the stricter one.
- **AI-authorship estimate is not a verdict:** The model score is an estimate of authorship likelihood, not proof of AI generation and not a calibrated probability. Always keep human judgment in charge.
- **Slop Score is independent of authorship:** It measures writing-quality signals (repetition, filler, structure, vocabulary) only. It does not imply AI-generated text is low quality, nor that human-written text is high quality.
- **Not a plagiarism detector:** This tool estimates likelihood of AI generation; it does not detect plagiarism, factual correctness, or originality.

---


