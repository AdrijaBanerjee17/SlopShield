"""Homepage for SlopShield – AI Slop Detector."""

from html import escape

import streamlit as st

from components.footer import render_footer
from components.navbar import navigate_to
from styles.design_system import HERO_HEADING_HIGHLIGHT, HERO_HEADING_PREFIX
from styles.theme import render_html
from utils.assets import get_image_data_uri


def _render_feature_card(
    image_file: str,
    title: str,
    description: str,
    tag: str,
    featured: bool = False,
) -> str:
    uri = get_image_data_uri(image_file)
    safe_title = escape(title)
    safe_desc = escape(description)
    safe_tag = escape(tag)
    art_html = f'<img src="{uri}" alt="{safe_title}"/>' if uri else ""
    featured_cls = " ss-feature-card-featured" if featured else ""
    pill_cls = "ss-pill-cyan" if featured else "ss-pill-violet"

    return (
        f'<article class="ss-feature-card{featured_cls}">'
        f'<div class="ss-card-art-frame">{art_html}</div>'
        f'<h3 class="ss-feature-title">{safe_title}</h3>'
        f'<p class="ss-feature-desc">{safe_desc}</p>'
        f'<div class="ss-card-footer-row">'
        f'<span class="ss-pill {pill_cls}">{safe_tag}</span>'
        f'<span class="ss-circle-arrow" aria-hidden="true">→</span>'
        f"</div>"
        f"</article>"
    )


def render_dashboard() -> None:
    """Render the flagship SlopShield homepage."""
    hero_uri = get_image_data_uri("hero_ai_portal.jpg")
    neural_uri = get_image_data_uri("neural_text_prism.jpg")

    # ---------- Hero Section ----------
    with st.container(key="ss_home_hero"):
        left_col, right_col = st.columns([1.05, 1.0], gap="large", vertical_alignment="center")

        with left_col:
            render_html(
                f"""
                <div class="ss-eyebrow">
                    <span class="ss-eyebrow-dot"></span>
                    <span>AI Content Integrity · SlopShield</span>
                </div>
                <h1 class="ss-hero-title-lg">
                    {HERO_HEADING_PREFIX}<br/>
                    <span class="ss-gradient-accent">{HERO_HEADING_HIGHLIGHT}</span>
                </h1>
                <p class="ss-hero-lead">
                    SlopShield is a calm, transparent workspace designed to help writers,
                    editors, and teams spot repetitive, hollow AI slop and elevate
                    authentic, high-signal content.
                </p>
                """
            )

            with st.container(key="ss_hero_ctas"):
                cta_primary_col, cta_secondary_col, _ = st.columns([1.65, 1.15, 0.25], vertical_alignment="center")
                with cta_primary_col:
                    if st.button(
                        "Analyse Your Text →",
                        key="hero_cta_analyze",
                        type="primary",
                        width="stretch",
                    ):
                        navigate_to("Text Analyzer")
                with cta_secondary_col:
                    if st.button(
                        "How It Works",
                        key="hero_cta_about",
                        type="secondary",
                        width="stretch",
                    ):
                        navigate_to("About")

            render_html(
                """
                <div class="ss-hero-micro">
                    <span>✦ No fake demo scores</span>
                    <span>◈ Modular ML-ready frontend</span>
                    <span>◎ Built for clarity</span>
                </div>
                """
            )

        with right_col:
            hero_img = (
                f'<img class="ss-hero-art" src="{hero_uri}" alt="Abstract glowing 3D AI shield portal"/>'
                if hero_uri
                else ""
            )
            render_html(
                f"""
                <div class="ss-hero-visual-wrap">
                    <div class="ss-hero-aura"></div>
                    {hero_img}
                </div>
                """
            )

    # ---------- Feature Showcase (3 Elevated Glass Cards) ----------
    render_html(
        """
        <div class="ss-sec-head">
            <div>
                <div class="ss-sec-kicker">Core Capabilities</div>
                <h2 class="ss-sec-title">Built for <span class="ss-gradient-cyan">Signal &amp; Precision</span></h2>
            </div>
            <p class="ss-sec-desc">
                Three focused layers designed to evaluate writing quality beyond a
                simplistic binary guess once the detection engine is connected.
            </p>
        </div>
        """
    )

    cards_html = "".join(
        [
            _render_feature_card(
                "icon_ai_detect.jpg",
                "AI Detection",
                (
                    "Examine probabilistic cues of synthetic drafting to understand "
                    "whether a passage reads like machine-generated output."
                ),
                "Planned Engine",
                featured=False,
            ),
            _render_feature_card(
                "icon_slop_shield.jpg",
                "Slop Analysis",
                (
                    "Look past authorship to surface generic filler, repetitive "
                    "templates, cliché transitions, and low-substance phrasing."
                ),
                "Core Focus",
                featured=True,
            ),
            _render_feature_card(
                "icon_clarity_signal.jpg",
                "Clarity Signals",
                (
                    "Distinguish carefully edited, meaningful prose from unrefined "
                    "noise so real ideas stand out effortlessly."
                ),
                "Transparent UI",
                featured=False,
            ),
        ]
    )
    render_html(f'<div class="ss-showcase-grid">{cards_html}</div>')

    # ---------- Asymmetric Feature Story Band ----------
    neural_img = (
        f'<img class="ss-split-visual" src="{neural_uri}" alt="Glowing holographic neural network intelligence sphere"/>'
        if neural_uri
        else ""
    )
    render_html(
        f"""
        <section class="ss-split-band">
            <div class="ss-split-grid">
                <div>
                    <div class="ss-sec-kicker">Beyond Simple Labels</div>
                    <h2 class="ss-split-title">
                        Intelligence Designed to Protect <span class="ss-gradient-cyan">Authentic Thought</span>
                    </h2>
                    <p class="ss-split-body">
                        Not every AI-assisted sentence is bad — and not every generic
                        paragraph comes from a machine. SlopShield separates the question
                        of <strong>how text was produced</strong> from whether it actually
                        <strong>says something real</strong>.
                    </p>
                    <p class="ss-split-body" style="margin-bottom: 0;">
                        Today's release delivers the full frontend design system and
                        analyzer workspace. When the ML backend connects in Phase 2, every
                        probability gauge and indicator will light up with real model data.
                    </p>
                </div>
                <div class="ss-split-visual-wrap">
                    {neural_img}
                </div>
            </div>
        </section>
        """
    )

    # ---------- Simple 3-Step Workflow ----------
    render_html(
        """
        <div class="ss-sec-head-center">
            <div class="ss-sec-kicker">Seamless Workflow</div>
            <h2 class="ss-sec-title">From Draft to <span class="ss-gradient-accent">Clear Insight</span></h2>
            <p class="ss-sec-desc">
                A distraction-free three-step experience built to keep writing front and center.
            </p>
        </div>
        <div class="ss-grid-3">
            <div class="ss-glass-card">
                <div class="ss-step-badge">01</div>
                <h3 class="ss-card-h3">Enter Your Text</h3>
                <p class="ss-card-p">
                    Paste essays, blog posts, emails, or reports into the spacious Text
                    Analyzer workspace with live word and character tracking.
                </p>
            </div>
            <div class="ss-glass-card">
                <div class="ss-step-badge">02</div>
                <h3 class="ss-card-h3">Analyse Signals</h3>
                <p class="ss-card-p">
                    Trigger inspection with one click. Once ML integration is live,
                    linguistic classifiers evaluate probability and slop patterns.
                </p>
            </div>
            <div class="ss-glass-card">
                <div class="ss-step-badge">03</div>
                <h3 class="ss-card-h3">Review Honestly</h3>
                <p class="ss-card-p">
                    Read structured AI probability and slop indicator panels designed
                    for nuance, clarity, and zero fabricated metrics.
                </p>
            </div>
        </div>
        """
    )

    # ---------- Closing CTA Banner ----------
    with st.container(key="ss_closing_cta"):
        cta_text_col, cta_btn_col = st.columns([2.2, 1.0], vertical_alignment="center")
        with cta_text_col:
            render_html(
                """
                <h3 class="ss-cta-banner-title">
                    Ready to explore the <span class="ss-gradient-cyan">Text Analyzer</span>?
                </h3>
                <p class="ss-cta-banner-sub">
                    Test the live editor, word and character counters, and dedicated empty-state analysis workspace.
                </p>
                """
            )
        with cta_btn_col:
            if st.button(
                "Analyse Your Text →",
                key="closing_cta_analyze",
                type="primary",
                width="stretch",
            ):
                navigate_to("Text Analyzer")

    render_footer()
