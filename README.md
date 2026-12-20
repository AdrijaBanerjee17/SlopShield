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

## Roadmap

- [x] **Stage 1 — Frontend Experience**: Unified design system, bespoke visuals, navigation, Homepage, Text Analyzer workspace, About page, and honest empty states.
- [ ] **Stage 2 — ML Detection Engine**: Connect trained NLP/ML models to power real AI probability gauges and slop indicator breakdowns.
- [ ] **Stage 3 — History & Reports**: Optional session comparisons and exportable reports.
