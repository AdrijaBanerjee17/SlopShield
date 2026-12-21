"""Dedicated analysis results panel with AI Likelihood and Slop Score.

Stage 3: renders *real* results from the Stage 2 AI-authorship detector
(ml/predict.py) and the independent NLP slop analyzer (ml/slop_analyzer.py).
AI authorship detection is shown separately from writing-quality analysis --
an AI label is never presented as a quality verdict.

Empty, error, short-text, and long-text cases are all handled explicitly.
"""

from html import escape

from styles.theme import render_html
from utils.text_metrics import TextMetrics

SLOP_INDICATOR_ORDER = [
    "Repetitive Phrasing",
    "Generic Filler Density",
    "Structural Uniformity",
    "Voice Originality",
]

GAUGE_ARC_DEG = 270


def _slop_colour(score: float) -> str:
    if score < 30:
        return "#38bdf8"      # cyan — low slop
    if score < 60:
        return "#8b5cf6"      # violet — moderate
    return "#f59e0b"          # amber — high slop


def _ai_colour(probability: float) -> str:
    return "#8b5cf6" if probability >= 0.5 else "#38bdf8"


def _level_badge_colour(level: str) -> str:
    return {"Low": "#38bdf8", "Moderate": "#8b5cf6", "High": "#f59e0b"}.get(
        level, "#cbd5e1"
    )


def _gauge_html(value: float, title: str, desc: str, colour: str, cap: str) -> str:
    """Render the reusable gauge ring (reuses .ss-gauge-* CSS tokens)."""
    end_deg = 220 + (value / 100.0) * GAUGE_ARC_DEG
    return f"""
    <div class="ss-prob-card">
        <div class="ss-gauge-ring" style="
            background: conic-gradient(
                from 220deg,
                {colour} 0deg,
                {colour} {end_deg:.1f}deg,
                rgba(148, 163, 184, 0.12) {end_deg:.1f}deg 360deg
            );">
            <div class="ss-gauge-inner">
                <span class="ss-gauge-dash">{value:g}</span>
                <span class="ss-gauge-cap">{escape(cap)}</span>
            </div>
        </div>
        <div>
            <h4 class="ss-prob-title">{escape(title)}</h4>
            <p class="ss-prob-desc">{escape(desc)}</p>
        </div>
    </div>
    """


def _indicator_card(indicator: dict) -> str:
    """Single slop-indicator card with a mini progress bar."""
    colour = _level_badge_colour(indicator["level"])
    pct = indicator["score"]
    return f"""
    <div class="ss-indicator-card">
        <div class="ss-indicator-top">
            <span class="ss-indicator-label">{escape(indicator['name'])}</span>
            <span class="ss-indicator-status" style="color:{colour}">{indicator['score']:.0f}/100</span>
        </div>
        <div class="ss-indicator-track" style="--pct:{pct};">
            <div class="ss-indicator-fill" style="width:{pct}%; background:{colour};"></div>
        </div>
        <p class="ss-prob-desc" style="margin:0.4rem 0 0 0; font-size:0.78rem;">
            {escape(indicator['detail'])}
        </p>
        {f'<p class="ss-prob-desc" style="margin:0.2rem 0 0 0; font-size:0.78rem; color:#38bdf8;"><strong>Try:</strong> {escape(indicator["suggestion"])}</p>' if indicator.get("suggestion") else ""}
    </div>
    """
# ---------------------------------------------------------------------------
# Public renderer
# ---------------------------------------------------------------------------

def render_analysis_panel(
    submitted_text: str | None = None,
    metrics: TextMetrics | None = None,
    ai_result=None,
    slop_result=None,
    ai_error: str | None = None,
    slop_error: str | None = None,
    explanation=None,
    reliability: dict | None = None,
) -> None:
    """Render the dedicated results workspace.

    Shows real AI-authorship and slop-analysis results when available, polished
    empty states when there is nothing to show, and clear error boxes when the
    model or analyzer cannot run. AI authorship and writing quality are always
    presented as separate, independent signals.
    """

    # ---------- Empty state ----------
    if not submitted_text or metrics is None:
        render_html(
            f"""
            <div class="ss-panel-head">
                <div>
                    <h3 class="ss-panel-title">Analysis Results</h3>
                    <p class="ss-panel-sub">Dedicated AI likelihood and slop signal workspace</p>
                </div>
            </div>
            <div class="ss-prob-card">
                <div class="ss-gauge-ring">
                    <div class="ss-gauge-inner">
                        <span class="ss-gauge-dash">—</span>
                        <span class="ss-gauge-cap">Pending</span>
                    </div>
                </div>
                <div>
                    <h4 class="ss-prob-title">AI Likelihood Estimate</h4>
                    <p class="ss-prob-desc">
                        No text analysed yet. Run the connected ML model to see
                        likelihood estimates and confidence context.
                    </p>
                </div>
            </div>
            <div class="ss-prob-card">
                <div class="ss-gauge-ring">
                    <div class="ss-gauge-inner">
                        <span class="ss-gauge-dash">—</span>
                        <span class="ss-gauge-cap">Pending</span>
                    </div>
                </div>
                <div>
                    <h4 class="ss-prob-title">Slop Score</h4>
                    <p class="ss-prob-desc">
                        No text analysed yet. Run the writing-quality analyzer to
                        see the explainable slop score and per-indicator breakdown.
                    </p>
                </div>
            </div>
            <div class="ss-subsection-label">Slop Indicators · Awaiting Model</div>
            <div class="ss-indicators-grid">
                {''.join(_indicator_card({"name": n, "score": 0.0, "level": "Low", "detail": "", "suggestion": ""}) for n in SLOP_INDICATOR_ORDER)}
            </div>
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

    # ---------- Error states ----------
    if ai_error:
        render_html(
            f"""
            <div class="ss-warn-box">
                <strong>AI detection unavailable.</strong> {escape(ai_error)}
            </div>
            """
        )
    if slop_error:
        render_html(
            f"""
            <div class="ss-warn-box" style="border-color: rgba(167, 139, 250, 0.34); background: rgba(139, 92, 246, 0.10); color: #ddd6fe;">
                <strong>Slop analysis unavailable.</strong> {escape(slop_error)}
            </div>
            """
        )

    # ---------- Reliability warnings ------------
    if reliability and not reliability.get("reliable", True):
        for msg in reliability.get("messages", []):
            render_html(
                f"""
                <div class="ss-warn-box" style="border-color: rgba(167, 139, 250, 0.34); background: rgba(139, 92, 246, 0.10); color: #ddd6fe;">
                    <strong>Reliability notice:</strong> {escape(msg)}
                </div>
                """
            )

    # ---------- Results state ----------
    preview = submitted_text.strip()
    if len(preview) > 260:
        preview = preview[:260].rstrip() + "..."
    safe_preview = escape(preview)

    render_html(
        f"""
        <div class="ss-panel-head">
            <div>
                <h3 class="ss-panel-title">Analysis Results</h3>
                <p class="ss-panel-sub">Real AI-authorship and writing-quality signals</p>
            </div>
        </div>
        """
    )

    # AI Likelihood Estimate gauge
    if ai_result is not None:
        ai_pct = round(ai_result.ai_probability * 100.0, 1)
        desc = (
            f"Model: {escape(ai_result.model)} · "
            f"{'AI-generated' if ai_result.label == 1 else 'human-written'} authorship estimate. "
            "This is an authorship signal, not a quality verdict."
        )
        render_html(_gauge_html(ai_pct, "AI Likelihood Estimate", desc, _ai_colour(ai_result.ai_probability), "/100 estimate"))
    else:
        render_html(_gauge_html(0, "AI Likelihood Estimate", "AI detection unavailable", "#cbd5e1", "N/A"))

    # ---------- Explainability ----------
    if explanation is not None:
        ai_items = "".join(
            f'<li style="margin-bottom:0.3rem; font-size:0.84rem; color:#cbd8f0;">{escape(f.feature)} <span style="color:#8b5cf6; font-size:0.72rem;">(+{f.contribution:.3f})</span></li>'
            for f in explanation.top_ai_features
        )
        human_items = "".join(
            f'<li style="margin-bottom:0.3rem; font-size:0.84rem; color:#cbd8f0;">{escape(f.feature)} <span style="color:#38bdf8; font-size:0.72rem;">({f.contribution:.3f})</span></li>'
            for f in explanation.top_human_features
        )
        render_html(
            f"""
            <div class="ss-subsection-label">Explainability — Feature Contributions</div>
            <div class="ss-grid-2">
                <div class="ss-glass-card">
                    <h4 class="ss-card-h3" style="font-size:0.9rem;">Pushes toward AI-generated</h4>
                    <ul style="margin:0.4rem 0 0 1.1rem; padding:0; list-style:disc; color:#cbd8f0;">
                        {ai_items if ai_items else '<li style="color:var(--ss-text-muted);">No AI-pushing features found.</li>'}
                    </ul>
                </div>
                <div class="ss-glass-card">
                    <h4 class="ss-card-h3" style="font-size:0.9rem;">Pushes toward human-written</h4>
                    <ul style="margin:0.4rem 0 0 1.1rem; padding:0; list-style:disc; color:#cbd8f0;">
                        {human_items if human_items else '<li style="color:var(--ss-text-muted);">No human-pushing features found.</li>'}
                    </ul>
                </div>
            </div>
            <p class="ss-prob-desc" style="margin-top:0.5rem; font-size:0.74rem; color:var(--ss-text-muted);">
                Feature contributions show which words most influence the AI-authorship score.
                Based on the trained TF-IDF + Linear SVM model. Global top AI indicators:
                {", ".join(f"{f} ({c:+.3f})" for f, c in explanation.global_top_ai[:5])}.
            </p>
            """
        )

    # Slop Score gauge
    if slop_result is not None:
        slop_pct = round(slop_result.overall_score, 1)
        desc = (
            f"Overall slop score {slop_pct}/100. "
            "Writing-quality signals only — independent of authorship."
        )
        render_html(_gauge_html(slop_pct, "Slop Score", desc, _slop_colour(slop_pct), "/100 slop"))
    # ---------- Text statistics ----------
    render_html(
        f"""
        <div class="ss-subsection-label">Text Statistics</div>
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
                <div class="ss-counter-value">{metrics.paragraphs:,}</div>
                <div class="ss-counter-name">Paragraphs</div>
            </div>
            <div class="ss-counter-pill">
                <div class="ss-counter-value">{slop_result.stats['sentences'] if slop_result else 0:,}</div>
                <div class="ss-counter-name">Sentences</div>
            </div>
        </div>
        """
    )

    # ---------- Slop indicators ----------
    if slop_result is not None:
        ordered = sorted(
            slop_result.indicators,
            key=lambda i: SLOP_INDICATOR_ORDER.index(i.name)
            if i.name in SLOP_INDICATOR_ORDER else 99,
        )
        render_html(
            '<div class="ss-subsection-label">Slop Indicators</div>'
            '<div class="ss-indicators-grid">'
            + "".join(_indicator_card(i.to_dict() if hasattr(i, "to_dict") else i.__dict__) for i in ordered)
            + "</div>"
        )
    else:
        render_html(
            '<div class="ss-subsection-label">Slop Indicators · Unavailable</div>'
            '<div class="ss-indicators-grid">'
            + "".join(
                _indicator_card({"name": n, "score": 0.0, "level": "Low", "detail": "", "suggestion": ""})
                for n in SLOP_INDICATOR_ORDER
            )
            + "</div>"
        )

    # ---------- Sentence-level insights ----------
    if slop_result is not None and slop_result.sentence_insights:
        insight_items = "".join(
            f"""
            <div class="ss-indicator-card" style="border:1px solid rgba(167, 139, 250, 0.24);">
                <div class="ss-indicator-top">
                    <span class="ss-indicator-label">Sentence {ins['index']+1} · {ins['words']} words</span>
                    <span class="ss-indicator-status" style="color:#8b5cf6">Review</span>
                </div>
                <div class="ss-prob-desc" style="margin:0.4rem 0 0 0; font-size:0.82rem;">
                    {escape(ins['text'])}
                </div>
                <div style="margin-top:0.3rem;">
                    {''.join(f'<span style="font-size:0.65rem; margin-right:0.25rem; color:#8b5cf6;">{escape(r)}</span>' for r in ins["reasons"])}
                </div>
            </div>
            """
            for ins in slop_result.sentence_insights[:6]
        )
        render_html(
            f"""
            <div class="ss-subsection-label">Sentence-Level Insights</div>
            {insight_items}
            <p class="ss-prob-desc" style="margin-top:0.5rem; font-size:0.78rem;">
                Sentences flagged for generic phrases, repeated openers, or unusual length.
                Showing up to 6.
            </p>
            """
        )

    # ---------- Improvement suggestions ----------
    if slop_result is not None and slop_result.suggestions:
        sugg_items = "".join(
            f'<li style="margin-bottom:0.35rem; font-size:0.86rem; color:#cbd8f0;">{escape(s)}</li>'
            for s in slop_result.suggestions
        )
        render_html(
            f"""
            <div class="ss-subsection-label">Improvement Suggestions</div>
            <ul style="margin:0.4rem 0 0 1.1rem; padding:0; list-style:disc; color:#cbd8f0;">
                {sugg_items}
            </ul>
            """
        )

    # ---------- Authorship vs quality note ----------
    render_html(
        """
        <div class="ss-pending-box" style="margin-top:1rem; border-color: rgba(56, 189, 248, 0.30); background: rgba(56, 189, 248, 0.08);">
            <h4 style="color:#38bdf8;">Authorship ≠ Quality</h4>
            <p class="ss-prob-desc" style="margin:0;">
                The AI-authorship estimate and the slop score measure different things.
                AI-generated text can be clear and high quality, and human-written text
                can be formulaic. Read both signals together and keep human judgment in charge.
            </p>
        </div>
        """
    )

    # ---------- Submitted text preview ----------
    render_html(
        f"""
        <div class="ss-subsection-label">Submitted Text Preview</div>
        <div class="ss-preview-box">{safe_preview}</div>
        """
    )
