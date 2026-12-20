"""Master CSS theme and safe HTML renderer for SlopShield.

Visual direction blends luminous atmospheric violet-cyan lighting and
frosted glassmorphism with deep midnight-navy holographic intelligence.
All tokens originate from styles/design_system.py for cross-page consistency.
"""

import textwrap

import streamlit as st

from styles.design_system import COLORS, FONTS, RADII


def _build_css() -> str:
    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');

:root {{
    --ss-bg-deep: {COLORS.bg_deep};
    --ss-bg-midnight: {COLORS.bg_midnight};
    --ss-bg-indigo: {COLORS.bg_indigo};
    --ss-glass: {COLORS.surface_glass};
    --ss-glass-strong: {COLORS.surface_glass_strong};
    --ss-spotlight: {COLORS.surface_spotlight};
    --ss-border: {COLORS.border_subtle};
    --ss-border-glow: {COLORS.border_glow};
    --ss-border-violet: {COLORS.border_violet};
    --ss-text: {COLORS.text_primary};
    --ss-text-secondary: {COLORS.text_secondary};
    --ss-text-muted: {COLORS.text_muted};
    --ss-violet: {COLORS.violet};
    --ss-lavender: {COLORS.lavender};
    --ss-blue: {COLORS.electric_blue};
    --ss-cyan: {COLORS.cyan};
    --ss-cyan-bright: {COLORS.cyan_bright};
    --ss-warm: {COLORS.warm_rim};
    --ss-radius-xl: {RADII.xl};
    --ss-radius-lg: {RADII.lg};
    --ss-radius-md: {RADII.md};
    --ss-radius-sm: {RADII.sm};
    --ss-radius-pill: {RADII.pill};
    --ss-font-display: {FONTS.display};
    --ss-font-body: {FONTS.body};
    --ss-font-mono: {FONTS.mono};
}}

/* ---------- Subtle Ambient Animations ---------- */
@keyframes ssFloatSlow {{
    0%, 100% {{ transform: translateY(0px) scale(1); }}
    50% {{ transform: translateY(-10px) scale(1.012); }}
}}

@keyframes ssGlowPulse {{
    0%, 100% {{ opacity: 0.62; transform: scale(1); }}
    50% {{ opacity: 0.92; transform: scale(1.05); }}
}}

@keyframes ssFadeUp {{
    from {{ opacity: 0; transform: translateY(14px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}

/* ---------- Global Canvas ---------- */
html, body, [class*="css"] {{
    font-family: var(--ss-font-body);
    color: var(--ss-text);
}}

.stApp {{
    background:
        radial-gradient(960px circle at 84% 6%, rgba(139, 92, 246, 0.24), transparent 46%),
        radial-gradient(840px circle at 62% 16%, rgba(56, 189, 248, 0.16), transparent 44%),
        radial-gradient(640px circle at 96% 24%, rgba(245, 208, 169, 0.08), transparent 40%),
        radial-gradient(920px circle at 8% 42%, rgba(37, 99, 235, 0.18), transparent 48%),
        radial-gradient(760px circle at 78% 72%, rgba(56, 189, 248, 0.12), transparent 50%),
        linear-gradient(180deg, #09112b 0%, #060d22 36%, #050a1b 70%, #040814 100%);
    color: var(--ss-text);
    overflow-x: hidden;
}}

/* Hide Streamlit chrome & empty sidebar for full-bleed platform look */
header[data-testid="stHeader"],
section[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"],
#MainMenu,
footer {{
    display: none !important;
}}

.block-container {{
    max-width: 1240px !important;
    padding-top: 1.2rem !important;
    padding-bottom: 2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
}}

/* Eliminate distracting default Streamlit gap spikes */
div[data-testid="stVerticalBlock"] {{
    gap: 0.75rem;
}}

/* ---------- Top Glass Navigation Bar ---------- */
.st-key-ss_navbar {{
    background: linear-gradient(135deg, rgba(12, 21, 50, 0.72), rgba(7, 14, 34, 0.66)) !important;
    backdrop-filter: blur(22px) !important;
    -webkit-backdrop-filter: blur(22px) !important;
    border: 1px solid rgba(173, 204, 255, 0.16) !important;
    border-radius: var(--ss-radius-pill) !important;
    padding: 0.55rem 0.85rem 0.55rem 1.15rem !important;
    margin-bottom: 1.6rem !important;
    box-shadow:
        0 18px 46px rgba(2, 6, 23, 0.50),
        inset 0 1px 0 rgba(255, 255, 255, 0.10) !important;
}}

.st-key-ss_navbar div[data-testid="stHorizontalBlock"] {{
    align-items: center !important;
    gap: 0.5rem !important;
}}

.ss-nav-brand {{
    display: inline-flex;
    align-items: center;
    gap: 0.72rem;
    text-decoration: none;
    padding: 0.1rem 0;
}}

.ss-nav-logo {{
    width: 36px;
    height: 36px;
    border-radius: 11px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, #8b5cf6 0%, #3b82f6 58%, #38bdf8 100%);
    box-shadow:
        0 6px 22px rgba(96, 165, 250, 0.40),
        inset 0 1px 0 rgba(255, 255, 255, 0.36);
    flex-shrink: 0;
}}

.ss-nav-wordmark {{
    font-family: var(--ss-font-display);
    font-size: 1.16rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: #ffffff;
    line-height: 1;
}}

.ss-nav-sub {{
    display: block;
    font-family: var(--ss-font-body);
    font-size: 0.64rem;
    font-weight: 600;
    letter-spacing: 0.10em;
    text-transform: uppercase;
    color: var(--ss-cyan-bright);
    margin-top: 2px;
    opacity: 0.9;
}}

/* Navbar Center Links (high specificity to override global primary/secondary pill styles) */
section[data-testid="stMain"] .st-key-ss_nav_links div[data-testid="stHorizontalBlock"] {{
    justify-content: center !important;
    gap: 0.25rem !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button {{
    background: transparent !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.48rem 0.85rem !important;
    min-height: 38px !important;
    box-shadow: none !important;
    white-space: nowrap !important;
    font-family: var(--ss-font-display) !important;
    font-size: 0.90rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em !important;
    transition: color 0.2s ease, background 0.2s ease, box-shadow 0.2s ease !important;
    transform: none !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button[kind="secondary"] {{
    background: transparent !important;
    border: none !important;
    color: rgba(214, 226, 255, 0.76) !important;
    box-shadow: none !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button[kind="secondary"]:hover {{
    color: #ffffff !important;
    background: rgba(148, 184, 255, 0.10) !important;
    transform: none !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button[kind="primary"] {{
    color: #ffffff !important;
    background: rgba(139, 92, 246, 0.14) !important;
    border: none !important;
    box-shadow: inset 0 -2px 0 #38bdf8, 0 0 18px rgba(56, 189, 248, 0.16) !important;
    border-radius: 10px !important;
    filter: none !important;
    transform: none !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button[kind="primary"]:hover {{
    background: rgba(139, 92, 246, 0.22) !important;
    box-shadow: inset 0 -2px 0 #7dd3fc, 0 0 22px rgba(56, 189, 248, 0.24) !important;
    transform: none !important;
}}

/* Navbar Right Pill CTA (single luminous white pill matching Reference 1) */
section[data-testid="stMain"] .st-key-ss_nav_cta .stButton > button {{
    background: linear-gradient(135deg, #ffffff 0%, #e0ecff 100%) !important;
    color: #071029 !important;
    border: 1px solid rgba(255, 255, 255, 0.85) !important;
    border-radius: var(--ss-radius-pill) !important;
    padding: 0.52rem 1.2rem !important;
    min-height: 40px !important;
    white-space: nowrap !important;
    font-family: var(--ss-font-display) !important;
    font-size: 0.88rem !important;
    font-weight: 700 !important;
    box-shadow:
        0 8px 24px rgba(125, 211, 252, 0.26),
        0 0 18px rgba(167, 139, 250, 0.22) !important;
    transition: transform 0.2s ease, box-shadow 0.22s ease !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_cta .stButton > button:hover {{
    transform: translateY(-1px) scale(1.015) !important;
    box-shadow:
        0 12px 30px rgba(56, 189, 248, 0.36),
        0 0 24px rgba(139, 92, 246, 0.32) !important;
}}

/* Hero CTA row: keep pill buttons sleek and single-line */
section[data-testid="stMain"] .st-key-ss_hero_ctas .stButton > button {{
    white-space: nowrap !important;
    padding-left: 1.35rem !important;
    padding-right: 1.35rem !important;
}}

/* ---------- Global Button System ---------- */
section[data-testid="stMain"] .stButton > button[kind="primary"] {{
    background: linear-gradient(135deg, #ffffff 0%, #dbeafe 55%, #ede9fe 100%) !important;
    color: #061029 !important;
    border: 1px solid rgba(255, 255, 255, 0.80) !important;
    border-radius: var(--ss-radius-pill) !important;
    padding: 0.72rem 1.55rem !important;
    font-family: var(--ss-font-display) !important;
    font-size: 0.94rem !important;
    font-weight: 700 !important;
    letter-spacing: -0.01em;
    box-shadow:
        0 12px 34px rgba(56, 189, 248, 0.24),
        0 0 26px rgba(139, 92, 246, 0.22) !important;
    transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.22s ease, filter 0.22s ease !important;
}}

section[data-testid="stMain"] .stButton > button[kind="primary"]:hover {{
    transform: translateY(-2px) !important;
    filter: brightness(1.04) !important;
    box-shadow:
        0 18px 40px rgba(56, 189, 248, 0.34),
        0 0 32px rgba(139, 92, 246, 0.34) !important;
}}

section[data-testid="stMain"] .stButton > button[kind="secondary"] {{
    background: rgba(14, 24, 54, 0.56) !important;
    backdrop-filter: blur(14px) !important;
    color: #e2ecff !important;
    border: 1px solid rgba(173, 204, 255, 0.24) !important;
    border-radius: var(--ss-radius-pill) !important;
    padding: 0.72rem 1.45rem !important;
    font-family: var(--ss-font-display) !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
    transition: all 0.22s ease !important;
}}

section[data-testid="stMain"] .stButton > button[kind="secondary"]:hover {{
    background: rgba(28, 46, 98, 0.72) !important;
    border-color: rgba(125, 211, 252, 0.50) !important;
    color: #ffffff !important;
    transform: translateY(-2px) !important;
}}

/* Override primary button inside the Analyzer action row for vibrant cyan-violet glow */
.st-key-ss_analyse_btn .stButton > button[kind="primary"] {{
    background: linear-gradient(135deg, #8b5cf6 0%, #3b82f6 52%, #06b6d4 100%) !important;
    color: #ffffff !important;
    border: 1px solid rgba(196, 181, 253, 0.45) !important;
    box-shadow:
        0 14px 36px rgba(59, 130, 246, 0.38),
        0 0 28px rgba(139, 92, 246, 0.32) !important;
}}

.st-key-ss_analyse_btn .stButton > button[kind="primary"]:hover {{
    box-shadow:
        0 18px 44px rgba(56, 189, 248, 0.46),
        0 0 36px rgba(139, 92, 246, 0.44) !important;
}}

/* ---------- Reusable Typography & Badges ---------- */
.ss-eyebrow {{
    display: inline-flex;
    align-items: center;
    gap: 0.48rem;
    padding: 0.38rem 0.92rem;
    border-radius: var(--ss-radius-pill);
    background: rgba(139, 92, 246, 0.14);
    border: 1px solid rgba(196, 181, 253, 0.30);
    backdrop-filter: blur(12px);
    color: #ddd6fe;
    font-family: var(--ss-font-display);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.11em;
    text-transform: uppercase;
    margin-bottom: 1.15rem;
}}

.ss-eyebrow-dot {{
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #38bdf8;
    box-shadow: 0 0 10px rgba(56, 189, 248, 0.95);
    display: inline-block;
}}

.ss-gradient-accent {{
    background: linear-gradient(96deg, #e0d4ff 0%, #c4b5fd 28%, #60a5fa 66%, #38bdf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}}

.ss-gradient-cyan {{
    background: linear-gradient(96deg, #7dd3fc 0%, #38bdf8 48%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}}

.ss-pill {{
    display: inline-flex;
    align-items: center;
    gap: 0.38rem;
    padding: 0.28rem 0.78rem;
    border-radius: var(--ss-radius-pill);
    font-family: var(--ss-font-display);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    white-space: nowrap;
}}

.ss-pill-cyan {{
    color: #bae6fd;
    background: rgba(14, 165, 233, 0.16);
    border: 1px solid rgba(56, 189, 248, 0.34);
}}

.ss-pill-violet {{
    color: #ddd6fe;
    background: rgba(139, 92, 246, 0.18);
    border: 1px solid rgba(167, 139, 250, 0.34);
}}

.ss-pill-glass {{
    color: #cbd5e1;
    background: rgba(148, 163, 184, 0.10);
    border: 1px solid rgba(148, 163, 184, 0.22);
}}

/* ---------- Hero Section (Homepage) ---------- */
.st-key-ss_home_hero {{
    position: relative;
    padding: 2.2rem 0 2.6rem 0;
    animation: ssFadeUp 0.65s ease both;
}}

.ss-hero-title-lg {{
    font-family: var(--ss-font-display);
    font-size: clamp(2.55rem, 5vw, 4.15rem);
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -0.04em;
    color: #ffffff;
    margin: 0 0 1.1rem 0;
}}

.ss-hero-lead {{
    font-family: var(--ss-font-body);
    font-size: clamp(1rem, 1.3vw, 1.12rem);
    line-height: 1.68;
    color: #b8c9e8;
    max-width: 530px;
    margin: 0 0 1.65rem 0;
}}

.ss-hero-micro {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 1.1rem;
    margin-top: 1.15rem;
    font-size: 0.80rem;
    color: var(--ss-text-muted);
}}

.ss-hero-micro span {{
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
}}

.ss-hero-visual-wrap {{
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 360px;
}}

.ss-hero-aura {{
    position: absolute;
    width: 82%;
    height: 82%;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(139, 92, 246, 0.34) 0%, rgba(56, 189, 248, 0.22) 45%, transparent 74%);
    filter: blur(42px);
    animation: ssGlowPulse 6s ease-in-out infinite;
    pointer-events: none;
}}

.ss-hero-art {{
    position: relative;
    width: 100%;
    max-width: 600px;
    object-fit: cover;
    mix-blend-mode: lighten;
    animation: ssFloatSlow 7s ease-in-out infinite;
    -webkit-mask-image: radial-gradient(ellipse 46% 45% at 50% 50%, #000 38%, rgba(0, 0, 0, 0.72) 62%, transparent 94%);
    mask-image: radial-gradient(ellipse 46% 45% at 50% 50%, #000 38%, rgba(0, 0, 0, 0.72) 62%, transparent 94%);
    filter: drop-shadow(0 28px 60px rgba(56, 189, 248, 0.26));
}}

/* ---------- Compact Subpage Hero ---------- */
.ss-subhero {{
    position: relative;
    overflow: hidden;
    padding: 2.3rem 2.5rem;
    border-radius: var(--ss-radius-xl);
    background:
        radial-gradient(560px circle at 90% 10%, rgba(139, 92, 246, 0.26), transparent 54%),
        radial-gradient(500px circle at 10% 90%, rgba(56, 189, 248, 0.20), transparent 54%),
        linear-gradient(145deg, rgba(14, 24, 56, 0.80), rgba(7, 13, 33, 0.86));
    border: 1px solid rgba(173, 204, 255, 0.18);
    backdrop-filter: blur(20px);
    box-shadow: 0 24px 58px rgba(2, 6, 23, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.08);
    margin: 0.4rem 0 1.8rem 0;
    animation: ssFadeUp 0.55s ease both;
}}

.ss-subhero-title {{
    font-family: var(--ss-font-display);
    font-size: clamp(1.9rem, 3.2vw, 2.75rem);
    font-weight: 800;
    line-height: 1.1;
    letter-spacing: -0.035em;
    color: #ffffff;
    margin: 0 0 0.7rem 0;
}}

.ss-subhero-lead {{
    font-size: 1.02rem;
    line-height: 1.65;
    color: #b8c9e8;
    max-width: 680px;
    margin: 0;
}}

/* ---------- Section Headers ---------- */
.ss-sec-head {{
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 1.5rem;
    margin: 3.4rem 0 1.65rem 0;
}}

.ss-sec-head-center {{
    text-align: center;
    max-width: 680px;
    margin: 3.6rem auto 2.1rem auto;
}}

.ss-sec-kicker {{
    font-family: var(--ss-font-display);
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--ss-cyan-bright);
    margin-bottom: 0.5rem;
}}

.ss-sec-title {{
    font-family: var(--ss-font-display);
    font-size: clamp(1.75rem, 2.8vw, 2.45rem);
    font-weight: 800;
    line-height: 1.14;
    letter-spacing: -0.03em;
    color: #ffffff;
    margin: 0;
}}

.ss-sec-desc {{
    font-size: 0.96rem;
    line-height: 1.65;
    color: var(--ss-text-secondary);
    max-width: 440px;
    margin: 0;
}}

.ss-sec-head-center .ss-sec-desc {{
    max-width: 600px;
    margin: 0.65rem auto 0 auto;
}}

/* ---------- 3-Card Elevated Showcase (Ref 1 Glass + Ref 2 Lifted Center) ---------- */
.ss-showcase-grid {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.35rem;
    align-items: stretch;
    margin-top: 0.6rem;
}}

.ss-feature-card {{
    position: relative;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    padding: 1.75rem 1.65rem 1.55rem 1.65rem;
    border-radius: 26px;
    background:
        radial-gradient(280px circle at 50% 0%, rgba(139, 92, 246, 0.22), transparent 68%),
        linear-gradient(160deg, rgba(16, 29, 68, 0.76), rgba(8, 15, 38, 0.88));
    border: 1px solid rgba(173, 204, 255, 0.16);
    backdrop-filter: blur(18px);
    box-shadow: 0 22px 50px rgba(2, 6, 23, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.10);
    transition: transform 0.3s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.28s ease, box-shadow 0.3s ease;
}}

.ss-feature-card:hover {{
    transform: translateY(-7px);
    border-color: rgba(125, 211, 252, 0.42);
    box-shadow:
        0 30px 64px rgba(2, 6, 23, 0.60),
        0 0 32px rgba(56, 189, 248, 0.16),
        inset 0 1px 0 rgba(255, 255, 255, 0.18);
}}

/* Center Spotlight Card (inspired by Ref 2!) */
.ss-feature-card-featured {{
    transform: translateY(-10px);
    background:
        radial-gradient(320px circle at 50% 0%, rgba(56, 189, 248, 0.36), transparent 65%),
        radial-gradient(280px circle at 50% 100%, rgba(139, 92, 246, 0.22), transparent 70%),
        linear-gradient(160deg, rgba(24, 52, 126, 0.84), rgba(11, 23, 62, 0.92));
    border: 1px solid rgba(125, 211, 252, 0.42);
    box-shadow:
        0 28px 66px rgba(14, 165, 233, 0.20),
        0 0 42px rgba(59, 130, 246, 0.22),
        inset 0 1px 0 rgba(255, 255, 255, 0.22);
}}

.ss-feature-card-featured:hover {{
    transform: translateY(-16px);
    border-color: rgba(186, 230, 253, 0.65);
    box-shadow:
        0 36px 76px rgba(56, 189, 248, 0.28),
        0 0 54px rgba(139, 92, 246, 0.26);
}}

.ss-card-art-frame {{
    width: 100%;
    height: 210px;
    border-radius: 18px;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    background: radial-gradient(circle at 50% 48%, rgba(56, 189, 248, 0.14), rgba(5, 11, 28, 0.92));
    border: 1px solid rgba(173, 204, 255, 0.12);
    margin-bottom: 1.25rem;
}}

.ss-card-art-frame img {{
    width: 100%;
    height: 100%;
    object-fit: contain;
    mix-blend-mode: lighten;
    transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
}}

.ss-feature-card:hover .ss-card-art-frame img {{
    transform: scale(1.06);
}}

.ss-feature-title {{
    font-family: var(--ss-font-display);
    font-size: 1.28rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: #ffffff;
    margin: 0 0 0.55rem 0;
}}

.ss-feature-desc {{
    font-size: 0.92rem;
    line-height: 1.62;
    color: var(--ss-text-secondary);
    margin: 0 0 1.2rem 0;
    flex-grow: 1;
}}

.ss-card-footer-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-top: 0.85rem;
    border-top: 1px solid rgba(173, 204, 255, 0.10);
}}

.ss-circle-arrow {{
    width: 34px;
    height: 34px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.18);
    color: #e0f2fe;
    font-size: 0.95rem;
    transition: transform 0.25s ease, background 0.25s ease;
}}

.ss-feature-card:hover .ss-circle-arrow {{
    transform: translateX(3px);
    background: rgba(56, 189, 248, 0.24);
    border-color: rgba(125, 211, 252, 0.52);
}}

/* ---------- Split Storytelling Band (Ref 2 inspired) ---------- */
.ss-split-band {{
    padding: 2.6rem 2.4rem;
    border-radius: var(--ss-radius-xl);
    background:
        radial-gradient(620px circle at 84% 50%, rgba(56, 189, 248, 0.18), transparent 56%),
        radial-gradient(480px circle at 12% 20%, rgba(139, 92, 246, 0.18), transparent 54%),
        linear-gradient(145deg, rgba(11, 20, 48, 0.72), rgba(6, 12, 30, 0.84));
    border: 1px solid rgba(173, 204, 255, 0.14);
    backdrop-filter: blur(18px);
    box-shadow: 0 26px 64px rgba(2, 6, 23, 0.45);
    margin: 2.6rem 0 1.4rem 0;
}}

.ss-split-grid {{
    display: grid;
    grid-template-columns: 1.08fr 0.92fr;
    gap: 2.4rem;
    align-items: center;
}}

.ss-split-title {{
    font-family: var(--ss-font-display);
    font-size: clamp(1.75rem, 2.7vw, 2.35rem);
    font-weight: 800;
    line-height: 1.14;
    letter-spacing: -0.03em;
    color: #ffffff;
    margin: 0 0 1rem 0;
}}

.ss-split-body {{
    font-size: 0.98rem;
    line-height: 1.72;
    color: #b8c9e8;
    margin: 0 0 1rem 0;
}}

.ss-split-visual-wrap {{
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
}}

.ss-split-visual {{
    width: 100%;
    max-width: 460px;
    object-fit: cover;
    mix-blend-mode: lighten;
    -webkit-mask-image: radial-gradient(ellipse 46% 46% at 50% 50%, #000 44%, rgba(0, 0, 0, 0.70) 68%, transparent 95%);
    mask-image: radial-gradient(ellipse 46% 46% at 50% 50%, #000 44%, rgba(0, 0, 0, 0.70) 68%, transparent 95%);
    filter: drop-shadow(0 24px 48px rgba(56, 189, 248, 0.28));
    animation: ssFloatSlow 8s ease-in-out infinite;
}}

/* ---------- Glassmorphic Grids & Cards ---------- */
.ss-grid-2 {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.25rem;
}}

.ss-grid-3 {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.2rem;
}}

.ss-glass-card {{
    position: relative;
    overflow: hidden;
    padding: 1.65rem 1.7rem;
    border-radius: var(--ss-radius-lg);
    background: linear-gradient(155deg, rgba(16, 28, 64, 0.66), rgba(8, 15, 36, 0.80));
    border: 1px solid rgba(173, 204, 255, 0.14);
    backdrop-filter: blur(16px);
    box-shadow: 0 18px 42px rgba(2, 6, 23, 0.36), inset 0 1px 0 rgba(255, 255, 255, 0.07);
    transition: transform 0.24s ease, border-color 0.24s ease;
    height: 100%;
}}

.ss-glass-card:hover {{
    transform: translateY(-4px);
    border-color: rgba(125, 211, 252, 0.36);
}}

.ss-glass-card-accent {{
    background:
        radial-gradient(380px circle at 92% 10%, rgba(139, 92, 246, 0.24), transparent 58%),
        radial-gradient(320px circle at 10% 90%, rgba(56, 189, 248, 0.18), transparent 58%),
        linear-gradient(155deg, rgba(20, 34, 78, 0.80), rgba(9, 17, 44, 0.88));
    border: 1px solid rgba(167, 139, 250, 0.38);
}}

.ss-step-badge {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 34px;
    height: 34px;
    border-radius: 11px;
    font-family: var(--ss-font-mono);
    font-size: 0.80rem;
    font-weight: 600;
    color: #ffffff;
    background: linear-gradient(135deg, #8b5cf6 0%, #3b82f6 55%, #06b6d4 100%);
    box-shadow: 0 8px 20px rgba(59, 130, 246, 0.32);
    margin-bottom: 1rem;
}}

.ss-card-h3 {{
    font-family: var(--ss-font-display);
    font-size: 1.12rem;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.015em;
    margin: 0 0 0.5rem 0;
}}

.ss-card-p {{
    font-size: 0.92rem;
    line-height: 1.64;
    color: var(--ss-text-secondary);
    margin: 0;
}}

.ss-compare-list {{
    list-style: none;
    padding: 0;
    margin: 1rem 0 0 0;
}}

.ss-compare-list li {{
    position: relative;
    padding-left: 1.35rem;
    margin-bottom: 0.62rem;
    font-size: 0.91rem;
    line-height: 1.55;
    color: #cbd8f0;
}}

.ss-compare-list li::before {{
    content: "";
    position: absolute;
    left: 0;
    top: 0.55em;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #38bdf8;
    box-shadow: 0 0 8px rgba(56, 189, 248, 0.8);
}}

.ss-glass-card-accent .ss-compare-list li::before {{
    background: #a78bfa;
    box-shadow: 0 0 8px rgba(167, 139, 250, 0.85);
}}

/* ---------- Closing CTA Banner (Ref 1 inspired) ---------- */
.st-key-ss_closing_cta {{
    position: relative;
    overflow: hidden;
    padding: 2.3rem 2.5rem !important;
    margin: 3rem 0 1.4rem 0 !important;
    border-radius: var(--ss-radius-xl) !important;
    background:
        radial-gradient(520px circle at 85% 20%, rgba(139, 92, 246, 0.30), transparent 55%),
        radial-gradient(480px circle at 15% 85%, rgba(56, 189, 248, 0.24), transparent 55%),
        linear-gradient(135deg, rgba(17, 30, 68, 0.82), rgba(9, 17, 42, 0.92)) !important;
    border: 1px solid rgba(167, 139, 250, 0.28) !important;
    backdrop-filter: blur(22px) !important;
    box-shadow: 0 28px 66px rgba(2, 6, 23, 0.52), inset 0 1px 0 rgba(255, 255, 255, 0.12) !important;
}}

.ss-cta-banner-title {{
    font-family: var(--ss-font-display);
    font-size: clamp(1.55rem, 2.5vw, 2.15rem);
    font-weight: 800;
    letter-spacing: -0.03em;
    color: #ffffff;
    margin: 0 0 0.45rem 0;
}}

.ss-cta-banner-sub {{
    font-size: 0.96rem;
    color: #c2d2ee;
    margin: 0;
}}

/* ---------- Text Analyzer Workspace ---------- */
div[data-testid="stVerticalBlockBorderWrapper"] {{
    background: linear-gradient(155deg, rgba(14, 24, 56, 0.72), rgba(7, 13, 33, 0.86)) !important;
    border: 1px solid rgba(173, 204, 255, 0.18) !important;
    border-radius: 24px !important;
    padding: 1.55rem 1.6rem !important;
    backdrop-filter: blur(20px) !important;
    box-shadow: 0 24px 58px rgba(2, 6, 23, 0.48), inset 0 1px 0 rgba(255, 255, 255, 0.08) !important;
}}

.ss-panel-head {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.8rem;
    margin-bottom: 1rem;
}}

.ss-panel-title {{
    font-family: var(--ss-font-display);
    font-size: 1.12rem;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.015em;
    margin: 0;
}}

.ss-panel-sub {{
    font-size: 0.83rem;
    color: var(--ss-text-secondary);
    margin: 0.15rem 0 0 0;
}}

div[data-testid="stTextArea"] textarea {{
    background: rgba(4, 9, 24, 0.78) !important;
    border: 1px solid rgba(173, 204, 255, 0.22) !important;
    border-radius: 18px !important;
    color: #f1f5f9 !important;
    font-family: var(--ss-font-body) !important;
    font-size: 0.96rem !important;
    line-height: 1.72 !important;
    padding: 1.15rem 1.25rem !important;
    transition: border-color 0.22s ease, box-shadow 0.22s ease !important;
}}

div[data-testid="stTextArea"] textarea::placeholder {{
    color: #6b7fa4 !important;
}}

div[data-testid="stTextArea"] textarea:focus {{
    border-color: #38bdf8 !important;
    box-shadow:
        0 0 0 3px rgba(56, 189, 248, 0.18),
        0 0 28px rgba(139, 92, 246, 0.20) !important;
    outline: none !important;
}}

.ss-counter-grid {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.72rem;
    margin: 0.95rem 0 0.55rem 0;
}}

.ss-counter-pill {{
    padding: 0.72rem 0.65rem;
    border-radius: 14px;
    background: rgba(5, 11, 28, 0.72);
    border: 1px solid rgba(173, 204, 255, 0.14);
    text-align: center;
}}

.ss-counter-value {{
    font-family: var(--ss-font-mono);
    font-size: 1.12rem;
    font-weight: 600;
    color: #f8fafc;
    line-height: 1.2;
}}

.ss-counter-name {{
    font-family: var(--ss-font-display);
    font-size: 0.66rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--ss-text-muted);
    margin-top: 0.22rem;
}}

.ss-hint-line {{
    font-size: 0.78rem;
    color: var(--ss-text-muted);
    margin: 0.15rem 0 1.05rem 0;
}}

.ss-hint-line code {{
    font-family: var(--ss-font-mono);
    font-size: 0.73rem;
    padding: 0.12rem 0.42rem;
    border-radius: 6px;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.22);
    color: #bae6fd;
}}

/* ---------- Dedicated Results Area: AI Probability & Slop Indicators ---------- */
.ss-prob-card {{
    display: flex;
    align-items: center;
    gap: 1.25rem;
    padding: 1.25rem 1.3rem;
    border-radius: 18px;
    background:
        radial-gradient(280px circle at 15% 50%, rgba(139, 92, 246, 0.22), transparent 68%),
        rgba(5, 11, 28, 0.78);
    border: 1px solid rgba(167, 139, 250, 0.24);
    margin-bottom: 1rem;
}}

.ss-gauge-ring {{
    position: relative;
    width: 92px;
    height: 92px;
    border-radius: 50%;
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    background: conic-gradient(from 220deg, rgba(139, 92, 246, 0.42) 0deg, rgba(56, 189, 248, 0.42) 95deg, rgba(148, 163, 184, 0.12) 95deg 360deg);
}}

.ss-gauge-inner {{
    width: 72px;
    height: 72px;
    border-radius: 50%;
    background: #060d22;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
}}

.ss-gauge-dash {{
    font-family: var(--ss-font-mono);
    font-size: 1.15rem;
    font-weight: 600;
    color: #e2e8f0;
    line-height: 1;
}}

.ss-gauge-cap {{
    font-size: 0.56rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--ss-text-muted);
    margin-top: 3px;
}}

.ss-prob-title {{
    font-family: var(--ss-font-display);
    font-size: 1rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0 0 0.25rem 0;
}}

.ss-prob-desc {{
    font-size: 0.84rem;
    line-height: 1.54;
    color: var(--ss-text-secondary);
    margin: 0;
}}

.ss-indicators-grid {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.72rem;
    margin-top: 0.55rem;
}}

.ss-indicator-card {{
    padding: 0.88rem 0.95rem;
    border-radius: 14px;
    background: rgba(6, 12, 30, 0.78);
    border: 1px solid rgba(173, 204, 255, 0.13);
}}

.ss-indicator-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.4rem;
    margin-bottom: 0.45rem;
}}

.ss-indicator-label {{
    font-family: var(--ss-font-display);
    font-size: 0.78rem;
    font-weight: 600;
    color: #dbeafe;
}}

.ss-indicator-status {{
    font-family: var(--ss-font-mono);
    font-size: 0.70rem;
    color: var(--ss-text-muted);
}}

.ss-indicator-track {{
    height: 5px;
    border-radius: var(--ss-radius-pill);
    background: rgba(148, 163, 184, 0.14);
    overflow: hidden;
}}

.ss-pending-box {{
    padding: 1rem 1.1rem;
    border-radius: 14px;
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.16), rgba(14, 165, 233, 0.14));
    border: 1px solid rgba(125, 211, 252, 0.30);
    margin-bottom: 0.95rem;
}}

.ss-pending-box h4 {{
    font-family: var(--ss-font-display);
    font-size: 0.94rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0 0 0.25rem 0;
}}

.ss-pending-box p {{
    font-size: 0.83rem;
    line-height: 1.54;
    color: #cbd8f0;
    margin: 0;
}}

.ss-preview-box {{
    padding: 0.88rem 1rem;
    border-radius: 14px;
    background: rgba(4, 9, 24, 0.82);
    border: 1px solid rgba(173, 204, 255, 0.14);
    font-size: 0.83rem;
    line-height: 1.58;
    color: #cbd8f0;
    white-space: pre-wrap;
    word-break: break-word;
    margin-top: 0.45rem;
}}

.ss-warn-box {{
    padding: 0.82rem 1rem;
    border-radius: 14px;
    background: rgba(245, 158, 11, 0.12);
    border: 1px solid rgba(251, 191, 36, 0.34);
    color: #fde68a;
    font-size: 0.86rem;
    margin-top: 0.7rem;
}}

.ss-subsection-label {{
    font-family: var(--ss-font-display);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: var(--ss-text-muted);
    margin: 0.9rem 0 0.25rem 0;
}}

/* ---------- Code Tree Block ---------- */
.ss-code-tree {{
    font-family: var(--ss-font-mono);
    font-size: 0.82rem;
    line-height: 1.75;
    color: #d6e4ff;
    background: rgba(4, 9, 24, 0.82);
    border: 1px solid rgba(173, 204, 255, 0.16);
    border-radius: 18px;
    padding: 1.25rem 1.4rem;
    overflow-x: auto;
    white-space: pre;
    margin: 0;
}}

/* ---------- Modern Footer ---------- */
.ss-footer-wrap {{
    margin-top: 3.4rem;
    padding-top: 1.8rem;
    border-top: 1px solid rgba(173, 204, 255, 0.14);
}}

.ss-footer-brand {{
    display: inline-flex;
    align-items: center;
    gap: 0.65rem;
    margin-bottom: 0.55rem;
}}

.ss-footer-desc {{
    font-size: 0.85rem;
    line-height: 1.58;
    color: var(--ss-text-muted);
    max-width: 340px;
    margin: 0;
}}

.ss-footer-col-title {{
    font-family: var(--ss-font-display);
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.10em;
    text-transform: uppercase;
    color: #dce8ff;
    margin-bottom: 0.55rem;
}}

.ss-footer-bottom {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.8rem;
    margin-top: 1.4rem;
    padding-top: 1.1rem;
    border-top: 1px solid rgba(173, 204, 255, 0.08);
    font-size: 0.79rem;
    color: var(--ss-text-muted);
}}

section[data-testid="stMain"] .st-key-ss_footer_links .stButton > button {{
    background: transparent !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.24rem 0 !important;
    min-height: auto !important;
    box-shadow: none !important;
    backdrop-filter: none !important;
    color: var(--ss-text-secondary) !important;
    font-size: 0.87rem !important;
    font-weight: 500 !important;
    justify-content: flex-start !important;
    transform: none !important;
}}

section[data-testid="stMain"] .st-key-ss_footer_links .stButton > button p {{
    width: 100%;
    text-align: left !important;
}}

section[data-testid="stMain"] .st-key-ss_footer_links .stButton > button:hover {{
    background: transparent !important;
    color: #7dd3fc !important;
    transform: translateX(3px) !important;
}}

/* ---------- Responsive Design ---------- */
@media (max-width: 1024px) {{
    .block-container {{
        padding-left: 1.25rem !important;
        padding-right: 1.25rem !important;
    }}

    section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button {{
        padding: 0.44rem 0.55rem !important;
        font-size: 0.84rem !important;
    }}

    section[data-testid="stMain"] .st-key-ss_nav_cta .stButton > button {{
        padding: 0.46rem 0.9rem !important;
        font-size: 0.82rem !important;
    }}

    section[data-testid="stMain"] .st-key-ss_hero_ctas .stButton > button {{
        padding: 0.65rem 0.95rem !important;
        font-size: 0.86rem !important;
    }}

    .ss-showcase-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }}

    .ss-feature-card-featured {{
        transform: none;
    }}

    .ss-feature-card-featured:hover {{
        transform: translateY(-7px);
    }}

    .ss-split-grid {{
        grid-template-columns: 1fr;
    }}
}}

@media (max-width: 720px) {{
    .block-container {{
        padding-top: 0.85rem !important;
        padding-left: 0.85rem !important;
        padding-right: 0.85rem !important;
    }}

    .st-key-ss_navbar {{
        border-radius: 22px !important;
        padding: 0.9rem 0.95rem !important;
    }}

    .st-key-ss_navbar div[data-testid="stHorizontalBlock"] {{
        gap: 0.55rem !important;
    }}

    .ss-nav-brand {{
        padding-bottom: 0.55rem;
        margin-bottom: 0.15rem;
        width: 100%;
        border-bottom: 1px solid rgba(173, 204, 255, 0.12);
    }}

    section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button {{
        padding: 0.45rem 0.65rem !important;
    }}

    .ss-subhero,
    .ss-split-band,
    .st-key-ss_closing_cta {{
        padding: 1.55rem 1.25rem !important;
    }}

    .ss-sec-head {{
        flex-direction: column;
        align-items: flex-start;
        gap: 0.65rem;
        margin-top: 2.5rem;
    }}

    .ss-showcase-grid,
    .ss-grid-2,
    .ss-grid-3,
    .ss-indicators-grid {{
        grid-template-columns: 1fr;
    }}

    .ss-counter-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }}

    .ss-prob-card {{
        flex-direction: column;
        align-items: flex-start;
    }}

    .ss-hero-visual-wrap {{
        min-height: 240px;
    }}
}}
</style>
"""


def inject_theme() -> None:
    """Inject SlopShield's unified custom CSS design system."""
    st.markdown(_build_css(), unsafe_allow_html=True)


def render_html(html: str, preserve_indent: bool = False) -> None:
    """Render raw HTML safely without accidental Markdown code-block parsing."""
    dedented = textwrap.dedent(html).strip()
    if not preserve_indent:
        dedented = "\n".join(line.lstrip() for line in dedented.splitlines() if line.strip())
    st.markdown(dedented, unsafe_allow_html=True)
