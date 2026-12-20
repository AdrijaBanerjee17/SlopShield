"""Main entry point for SlopShield – AI Slop Detector (Frontend Redesign)."""

import streamlit as st

from components.navbar import render_navbar
from pages_ui.about import render_about
from pages_ui.analyzer import render_analyzer
from pages_ui.dashboard import render_dashboard
from styles.theme import inject_theme

PAGE_ROUTES = {
    "Home": render_dashboard,
    "Text Analyzer": render_analyzer,
    "About": render_about,
}


def main() -> None:
    """Configure page metadata, inject design tokens, and render active view."""
    st.set_page_config(
        page_title="SlopShield — Detect the Noise. Discover the Real.",
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    inject_theme()
    active_page = render_navbar()

    render_page = PAGE_ROUTES.get(active_page, render_dashboard)
    render_page()


if __name__ == "__main__":
    main()
