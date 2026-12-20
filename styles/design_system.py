"""Centralized SlopShield design tokens.

Every page and component draws its colors, typography, spacing, shadows,
and border radii from this module to maintain a unified visual identity.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ColorTokens:
    bg_deep: str = "#040814"
    bg_midnight: str = "#070f26"
    bg_indigo: str = "#0c1738"
    surface_glass: str = "rgba(13, 24, 54, 0.56)"
    surface_glass_strong: str = "rgba(11, 21, 48, 0.78)"
    surface_spotlight: str = "rgba(22, 48, 118, 0.62)"
    border_subtle: str = "rgba(148, 184, 255, 0.14)"
    border_glow: str = "rgba(110, 198, 255, 0.36)"
    border_violet: str = "rgba(167, 139, 250, 0.38)"
    text_primary: str = "#f8fafc"
    text_secondary: str = "#b8c7e0"
    text_muted: str = "#7b8fb2"
    violet: str = "#8b5cf6"
    lavender: str = "#c4b5fd"
    electric_blue: str = "#3b82f6"
    cyan: str = "#38bdf8"
    cyan_bright: str = "#7dd3fc"
    warm_rim: str = "#f5d0a9"


@dataclass(frozen=True)
class RadiusTokens:
    pill: str = "999px"
    xl: str = "28px"
    lg: str = "22px"
    md: str = "16px"
    sm: str = "12px"


@dataclass(frozen=True)
class FontTokens:
    display: str = "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    body: str = "'Inter', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    mono: str = "'JetBrains Mono', ui-monospace, SFMono-Regular, monospace"


COLORS = ColorTokens()
RADII = RadiusTokens()
FONTS = FontTokens()

BRAND_NAME = "SlopShield"
BRAND_TAGLINE = "AI Slop Detector"
HERO_HEADING_PREFIX = "Detect the Noise."
HERO_HEADING_HIGHLIGHT = "Discover the Real."
