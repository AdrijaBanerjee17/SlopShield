"""Unified hero banner component for SlopShield interior pages."""

from html import escape

from styles.theme import render_html


def render_hero(
    eyebrow: str,
    title_prefix: str,
    title_highlight: str,
    subtitle: str,
) -> None:
    """Render a consistent atmospheric glass hero banner for interior pages."""
    render_html(
        f"""
        <section class="ss-subhero">
            <div class="ss-eyebrow">
                <span class="ss-eyebrow-dot"></span>
                <span>{escape(eyebrow)}</span>
            </div>
            <h1 class="ss-subhero-title">
                {escape(title_prefix)}
                <span class="ss-gradient-accent">{escape(title_highlight)}</span>
            </h1>
            <p class="ss-subhero-lead">{escape(subtitle)}</p>
        </section>
        """
    )
