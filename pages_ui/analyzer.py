"""Text Analyzer page for SlopShield."""

import streamlit as st

from components.analysis_panel import render_analysis_panel
from components.footer import render_footer
from components.hero import render_hero
from styles.theme import render_html
from utils.text_metrics import compute_text_metrics


def _clear_analyzer() -> None:
    """Safely reset text input and results state."""
    st.session_state["analyzer_text"] = ""
    st.session_state["submitted_text"] = None
    st.session_state["empty_warning"] = False


def render_analyzer() -> None:
    """Render the dedicated SlopShield text analyzer workspace."""
    if "analyzer_text" not in st.session_state:
        st.session_state["analyzer_text"] = ""
    if "submitted_text" not in st.session_state:
        st.session_state["submitted_text"] = None
    if "empty_warning" not in st.session_state:
        st.session_state["empty_warning"] = False

    render_hero(
        eyebrow="SlopShield · Text Analyzer",
        title_prefix="Inspect Your Draft with ",
        title_highlight="Clarity.",
        subtitle=(
            "Paste or write text below to monitor live word and character counts. "
            "Dedicated AI probability and slop indicator panels remain in empty state "
            "until the ML detection engine is connected."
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

    with results_col:
        with st.container(border=True):
            submitted = st.session_state.get("submitted_text")
            submitted_metrics = compute_text_metrics(submitted) if submitted else None
            render_analysis_panel(submitted_text=submitted, metrics=submitted_metrics)

    render_footer()
