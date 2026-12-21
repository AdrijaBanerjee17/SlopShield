"""Text Analyzer page for SlopShield.

Stage 3: connects the Stage 2 AI-authorship detection model and the
independent NLP slop analyzer to the Text Analyzer workspace. AI authorship
detection is kept separate from writing-quality analysis -- AI-generated text
is never treated as automatically low quality.
"""

import streamlit as st

from components.analysis_panel import render_analysis_panel
from components.footer import render_footer
from components.hero import render_hero
from ml.predict import explain_prediction, predict, reliability_flags
from ml.slop_analyzer import analyze_slop
from styles.theme import render_html
from utils.text_metrics import compute_text_metrics

# Texts shorter than this may produce less reliable AI / slop signals.
SHORT_TEXT_WORD_THRESHOLD = 10


def _clear_analyzer() -> None:
    """Safely reset text input and results state."""
    st.session_state["analyzer_text"] = ""
    st.session_state["submitted_text"] = None
    st.session_state["empty_warning"] = False
    st.session_state["ai_result"] = None
    st.session_state["slop_result"] = None
    st.session_state["ai_error"] = None
    st.session_state["slop_error"] = None
    st.session_state["explanation"] = None
    st.session_state["reliability"] = None


def _run_analysis(text: str) -> None:
    """Run AI detection, explainability, reliability, and slop analysis."""
    st.session_state["ai_result"] = None
    st.session_state["slop_result"] = None
    st.session_state["explanation"] = None
    st.session_state["reliability"] = None
    st.session_state["ai_error"] = None
    st.session_state["slop_error"] = None

    # AI-authorship detection (Stage 2 model) -- independent of slop analysis.
    try:
        st.session_state["ai_result"] = predict(text)
    except Exception as exc:  # model-loading or inference failure
        st.session_state["ai_error"] = str(exc)

    # Explainability -- which text features influence the AI-authorship score.
    try:
        st.session_state["explanation"] = explain_prediction(text)
    except Exception as exc:
        st.session_state["ai_error"] = (
            st.session_state.get("ai_error") or ""
        ) + (
            f"\nExplainability unavailable: {exc}"
            if st.session_state.get("ai_error")
            else f"Explainability unavailable: {exc}"
        )

    # Reliability flags -- short text, high filler, etc.
    try:
        st.session_state["reliability"] = reliability_flags(text)
    except Exception as exc:
        st.session_state["ai_error"] = (
            st.session_state.get("ai_error") or ""
        ) + (
            f"\nReliability check unavailable: {exc}"
            if st.session_state.get("ai_error")
            else f"Reliability check unavailable: {exc}"
        )

    # Writing-quality slop analysis (rule-based NLP) -- independent of AI.
    try:
        st.session_state["slop_result"] = analyze_slop(text)
    except Exception as exc:
        st.session_state["slop_error"] = str(exc)


def render_analyzer() -> None:
    """Render the dedicated SlopShield text analyzer workspace."""
    if "analyzer_text" not in st.session_state:
        st.session_state["analyzer_text"] = ""
    if "submitted_text" not in st.session_state:
        st.session_state["submitted_text"] = None
    if "empty_warning" not in st.session_state:
        st.session_state["empty_warning"] = False
    if "ai_result" not in st.session_state:
        st.session_state["ai_result"] = None
    if "slop_result" not in st.session_state:
        st.session_state["slop_result"] = None
    if "ai_error" not in st.session_state:
        st.session_state["ai_error"] = None
    if "slop_error" not in st.session_state:
        st.session_state["slop_error"] = None
    if "explanation" not in st.session_state:
        st.session_state["explanation"] = None
    if "reliability" not in st.session_state:
        st.session_state["reliability"] = None

    render_hero(
        eyebrow="SlopShield · Text Analyzer",
        title_prefix="Inspect Your Draft with ",
        title_highlight="Clarity.",
        subtitle=(
            "Paste or write text below to monitor live word and character counts. "
            "Click Analyse Text to run the AI-authorship detector and the slop "
            "writing-quality analyzer side by side."
        ),
    )

    editor_col, results_col = st.columns([1.08, 0.92], gap="large")

    with editor_col:
        with st.container(border=True):
            render_html(
                """
                <div class="ss-panel-head">
                    <div>
                        <h3 class="ss-panel-title">Text Workspace</h3>
                        <p class="ss-panel-sub">Articles, essays, emails, marketing copy, or drafts</p>
                    </div>
                    <span class="ss-pill ss-pill-violet">Editor Ready</span>
                </div>
                """
            )

            text_value = st.text_area(
                label="Text to analyse",
                key="analyzer_text",
                height=340,
                placeholder=(
                    "Paste or start typing your text here...\n\n"
                    "Tip: Press Ctrl + Enter (or click outside the box) to refresh "
                    "the live word and character counters."
                ),
                label_visibility="collapsed",
            )

            metrics = compute_text_metrics(text_value)

            render_html(
                f"""
                <div class="ss-counter-grid">
                    <div class="ss-counter-pill">
                        <div class="ss-counter-value">{metrics.words:,}</div>
                        <div class="ss-counter-name">Words</div>
                    </div>
                    <div class="ss-counter-pill">
                        <div class="ss-counter-value">{metrics.characters:,}</div>
                        <div class="ss-counter-name">Characters</div>
                    </div>
                    <div class="ss-counter-pill">
                        <div class="ss-counter-value">{metrics.characters_no_spaces:,}</div>
                        <div class="ss-counter-name">No Spaces</div>
                    </div>
                    <div class="ss-counter-pill">
                        <div class="ss-counter-value">{metrics.paragraphs:,}</div>
                        <div class="ss-counter-name">Paragraphs</div>
                    </div>
                </div>
                <p class="ss-hint-line">
                    Live counts update on blur, <code>Ctrl + Enter</code>, or when you click Analyse.
                </p>
                """
            )

            btn_analyse_col, btn_clear_col = st.columns([2.2, 1.0])
            with btn_analyse_col:
                with st.container(key="ss_analyse_btn"):
                    analyse_clicked = st.button(
                        "✦  Analyse Text",
                        key="analyzer_submit_btn",
                        type="primary",
                        width="stretch",
                    )
            with btn_clear_col:
                st.button(
                    "Clear",
                    key="analyzer_clear_btn",
                    type="secondary",
                    width="stretch",
                    on_click=_clear_analyzer,
                )

            if analyse_clicked:
                if text_value.strip():
                    st.session_state["submitted_text"] = text_value
                    st.session_state["empty_warning"] = False
                    _run_analysis(text_value)
                else:
                    st.session_state["submitted_text"] = None
                    st.session_state["empty_warning"] = True

            if st.session_state.get("empty_warning"):
                render_html(
                    """
                    <div class="ss-warn-box">
                        Please enter or paste some text before clicking <strong>Analyse Text</strong>.
                    </div>
                    """
                )

            # Short-text reliability note
            submitted = st.session_state.get("submitted_text")
            reliability = st.session_state.get("reliability")
            if submitted and reliability and not reliability["reliable"]:
                for msg in reliability["messages"]:
                    render_html(
                        f"""
                        <div class="ss-warn-box" style="border-color: rgba(167, 139, 250, 0.34); background: rgba(139, 92, 246, 0.10); color: #ddd6fe;">
                            <strong>Reliability notice:</strong> {msg}
                        </div>
                        """
                    )
            elif submitted and metrics.words and metrics.words < SHORT_TEXT_WORD_THRESHOLD:
                render_html(
                    f"""
                    <div class="ss-warn-box" style="border-color: rgba(167, 139, 250, 0.34); background: rgba(139, 92, 246, 0.10); color: #ddd6fe;">
                        <strong>Short text detected</strong> ({metrics.words} word(s)). AI-authorship
                        and slop signals may be less reliable on very short passages.
                    </div>
                    """
                )

    with results_col:
        with st.container(border=True):
            submitted = st.session_state.get("submitted_text")
            submitted_metrics = compute_text_metrics(submitted) if submitted else None
            render_analysis_panel(
                submitted_text=submitted,
                metrics=submitted_metrics,
                ai_result=st.session_state.get("ai_result"),
                slop_result=st.session_state.get("slop_result"),
                ai_error=st.session_state.get("ai_error"),
                slop_error=st.session_state.get("slop_error"),
                explanation=st.session_state.get("explanation"),
                reliability=st.session_state.get("reliability"),
            )

    render_footer()
