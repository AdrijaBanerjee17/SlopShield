"""Top glassmorphic navigation bar component for SlopShield."""

import streamlit as st

from styles.design_system import BRAND_NAME, BRAND_TAGLINE
from styles.theme import render_html

SHIELD_LOGO_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
    '<path d="M12 2.2L4.2 5.4V11.3C4.2 16.4 7.5 20.9 12 22.2C16.5 20.9 19.8 16.4 19.8 11.3V5.4L12 2.2Z" '
    'stroke="white" stroke-width="2" stroke-linejoin="round"/>'
    '<path d="M8.8 12.1L11 14.3L15.4 9.7" stroke="white" stroke-width="2.1" '
    'stroke-linecap="round" stroke-linejoin="round"/>'
    "</svg>"
)

NAV_LINKS = [
    ("Home", "Home"),
    ("Text Analyzer", "Text Analyzer"),
    ("About", "About"),
]


def navigate_to(page_key: str) -> None:
    """Update active page state and trigger a clean rerun if changed."""
    if st.session_state.get("active_page") != page_key:
        st.session_state["active_page"] = page_key
        st.rerun()


def render_navbar() -> str:
    """Render the unified top navigation bar and return the active page key."""
    if "active_page" not in st.session_state:
        st.session_state["active_page"] = "Home"

    with st.container(key="ss_navbar"):
        brand_col, links_col, cta_col = st.columns([1.85, 3.0, 1.5], vertical_alignment="center")

        with brand_col:
            render_html(
                f"""
                <div class="ss-nav-brand">
                    <div class="ss-nav-logo">{SHIELD_LOGO_SVG}</div>
                    <div>
                        <span class="ss-nav-wordmark">{BRAND_NAME}</span>
                        <span class="ss-nav-sub">{BRAND_TAGLINE}</span>
                    </div>
                </div>
                """
            )

        with links_col:
            with st.container(key="ss_nav_links"):
                nav_cols = st.columns([0.85, 1.55, 0.85], vertical_alignment="center")
                for col, (page_key, label) in zip(nav_cols, NAV_LINKS):
                    is_active = st.session_state["active_page"] == page_key
                    with col:
                        if st.button(
                            label,
                            key=f"topnav_{page_key.lower().replace(' ', '_')}",
                            type="primary" if is_active else "secondary",
                            width="stretch",
                        ):
                            navigate_to(page_key)

        with cta_col:
            with st.container(key="ss_nav_cta"):
                if st.button(
                    "Analyse Text →",
                    key="topnav_cta_analyze",
                    type="primary",
                    width="stretch",
                ):
                    navigate_to("Text Analyzer")

    return st.session_state["active_page"]
