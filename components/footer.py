"""Modern shared footer component for SlopShield."""

import streamlit as st

from components.navbar import SHIELD_LOGO_SVG, navigate_to
from styles.design_system import BRAND_NAME, BRAND_TAGLINE
from styles.theme import render_html


def render_footer() -> None:
    """Render a consistent modern footer across every SlopShield page."""
    render_html('<div class="ss-footer-wrap"></div>')

    brand_col, nav_col, status_col = st.columns([2.2, 1.1, 1.3], gap="large")

    with brand_col:
        render_html(
            f"""
            <div class="ss-footer-brand">
                <div class="ss-nav-logo">{SHIELD_LOGO_SVG}</div>
                <div>
                    <span class="ss-nav-wordmark">{BRAND_NAME}</span>
                    <span class="ss-nav-sub">{BRAND_TAGLINE}</span>
                </div>
            </div>
            <p class="ss-footer-desc">
                An AI content integrity platform built to separate thoughtful,
                human-level clarity from low-effort synthetic noise.
            </p>
            """
        )

    with nav_col:
        render_html('<div class="ss-footer-col-title">Platform</div>')
        with st.container(key="ss_footer_links"):
            if st.button("Home", key="footer_home", type="secondary"):
                navigate_to("Home")
            if st.button("Text Analyzer", key="footer_analyzer", type="secondary"):
                navigate_to("Text Analyzer")
            if st.button("About", key="footer_about", type="secondary"):
                navigate_to("About")

    with status_col:
        render_html(
            """
            <div class="ss-footer-col-title">Build Status</div>
            <span class="ss-pill ss-pill-cyan" style="margin-bottom: 0.65rem;">
                ● Frontend Preview
            </span>
            <p class="ss-footer-desc">
                UI architecture is complete. Machine learning detection models
                will connect in the next phase — no simulated scores are shown.
            </p>
            """
        )

    render_html(
        f"""
        <div class="ss-footer-bottom">
            <span>© 2026 {BRAND_NAME} · {BRAND_TAGLINE}</span>
            <span>Built with Python &amp; Streamlit · Modular Design System</span>
        </div>
        """
    )
