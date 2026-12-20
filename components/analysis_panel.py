"""Dedicated analysis results panel with AI Probability and Slop Indicators."""

from html import escape

from styles.theme import render_html
from utils.text_metrics import TextMetrics

SLOP_INDICATORS = [
    ("Repetitive Phrasing", "Pending ML"),
    ("Generic Filler Density", "Pending ML"),
    ("Structural Uniformity", "Pending ML"),
    ("Voice Originality", "Pending ML"),
]


def _render_indicator_grid() -> str:
    cards = "".join(
        f"""
        <div class="ss-indicator-card">
            <div class="ss-indicator-top">
                <span class="ss-indicator-label">{escape(label)}</span>
                <span class="ss-indicator-status">{escape(status)}</span>
            </div>
            <div class="ss-indicator-track"></div>
        </div>
        """
        for label, status in SLOP_INDICATORS
    )
    return f'<div class="ss-indicators-grid">{cards}</div>'


def render_analysis_panel(
    submitted_text: str | None = None,
    metrics: TextMetrics | None = None,
) -> None:
    """Render the dedicated results workspace.

    Displays polished empty states for AI Probability and Slop Indicators
    until real ML functionality is connected. When text is submitted, shows
    only deterministic counts and an escaped preview — never fake scores.
    """
    indicators_html = _render_indicator_grid()

    if not submitted_text or metrics is None:
        render_html(
            f"""
            <div class="ss-panel-head">
                <div>
                    <h3 class="ss-panel-title">Analysis Results</h3>
                    <p class="ss-panel-sub">Dedicated AI probability and slop signal workspace</p>
                </div>
                <span class="ss-pill ss-pill-glass">Empty State</span>
            </div>
            <div class="ss-prob-card">
                <div class="ss-gauge-ring">
                    <div class="ss-gauge-inner">
                        <span class="ss-gauge-dash">—</span>
                        <span class="ss-gauge-cap">Pending</span>
                    </div>
                </div>
                <div>
                    <h4 class="ss-prob-title">AI Probability</h4>
                    <p class="ss-prob-desc">
                        No text analysed yet. Once you run the connected ML model,
                        likelihood estimates and confidence context will appear here.
                    </p>
                </div>
            </div>
            <div class="ss-subsection-label">Slop Indicators · Awaiting Model</div>
            {indicators_html}
            <div class="ss-pending-box" style="margin-top: 1rem; margin-bottom: 0;">
                <h4>Ready for Your Draft</h4>
                <p>
                    Paste or type text on the left and click <strong>Analyse Text</strong>.
                    This frontend build never shows fabricated scores or mock verdicts.
                </p>
            </div>
            """
        )
        return

    preview = submitted_text.strip()
    if len(preview) > 260:
        preview = preview[:260].rstrip() + "..."
    safe_preview = escape(preview)

    render_html(
        f"""
        <div class="ss-panel-head">
            <div>
                <h3 class="ss-panel-title">Analysis Results</h3>
                <p class="ss-panel-sub">Input captured — waiting for ML detection backend</p>
            </div>
            <span class="ss-pill ss-pill-cyan">ML Pending</span>
        </div>
        <div class="ss-pending-box">
            <h4>Text Received — Detection Engine Not Connected Yet</h4>
            <p>
                Your draft is queued in the interface with real text counts below.
                No AI probability or slop score has been generated in this frontend build.
            </p>
        </div>
        <div class="ss-prob-card">
            <div class="ss-gauge-ring">
                <div class="ss-gauge-inner">
                    <span class="ss-gauge-dash">—</span>
                    <span class="ss-gauge-cap">No Score</span>
                </div>
            </div>
            <div>
                <h4 class="ss-prob-title">AI Probability · Pending ML</h4>
                <p class="ss-prob-desc">
                    Received <strong>{metrics.words:,} words</strong> and
                    <strong>{metrics.characters:,} characters</strong> across
                    <strong>{metrics.paragraphs:,} paragraph(s)</strong>.
                </p>
            </div>
        </div>
        <div class="ss-subsection-label">Slop Indicators · Awaiting Model</div>
        {indicators_html}
        <div class="ss-subsection-label">Submitted Text Preview</div>
        <div class="ss-preview-box">{safe_preview}</div>
        """
    )
