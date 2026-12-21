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
    --ss-surface: rgba(16, 28, 64, 0.55);
    --ss-border: {COLORS.border_subtle};
    --ss-border-strong: rgba(173, 204, 255, 0.22);
    --ss-text: {COLORS.text_primary};
    --ss-text-secondary: {COLORS.text_secondary};
    --ss-text-muted: {COLORS.text_muted};
    --ss-violet: {COLORS.violet};
    --ss-lavender: {COLORS.lavender};
    --ss-blue: {COLORS.electric_blue};
    --ss-cyan: {COLORS.cyan};
    --ss-cyan-bright: {COLORS.cyan_bright};
    --ss-warm: {COLORS.warm_rim};
    --ss-radius-lg: 10px;
    --ss-radius-md: 8px;
    --ss-radius-sm: 5px;
    --ss-font-display: {FONTS.display};
    --ss-font-body: {FONTS.body};
    --ss-font-mono: {FONTS.mono};
}}

/* ---------- Subtle Ambient Animations ---------- */
@keyframes ssFadeUp {{
    from {{ opacity: 0; transform: translateY(8px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}

/* ---------- Global Canvas ---------- */
html, body, [class*="css"] {{
    font-family: var(--ss-font-body);
    color: var(--ss-text);
}}

.stApp {{
    background:
        radial-gradient(960px circle at 84% 6%, rgba(139, 92, 246, 0.14), transparent 46%),
        radial-gradient(840px circle at 62% 16%, rgba(56, 189, 248, 0.10), transparent 44%),
        radial-gradient(920px circle at 8% 42%, rgba(37, 99, 235, 0.10), transparent 48%),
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
    max-width: 1100px !important;
    padding-top: 1rem !important;
    padding-bottom: 2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
}}

/* Eliminate distracting default Streamlit gap spikes */
div[data-testid="stVerticalBlock"] {{
    gap: 0.6rem;
}}

/* ---------- Top Navigation Bar ---------- */
.st-key-ss_navbar {{
    background: rgba(12, 21, 50, 0.55) !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(173, 204, 255, 0.12) !important;
    border-radius: var(--ss-radius-lg) !important;
    padding: 0.45rem 0.8rem 0.45rem 1.1rem !important;
    margin-bottom: 1.4rem !important;
    box-shadow: 0 12px 30px rgba(2, 6, 23, 0.40), inset 0 1px 0 rgba(255, 255, 255, 0.06) !important;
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
    width: 32px;
    height: 32px;
    border-radius: var(--ss-radius-sm);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, #8b5cf6 0%, #3b82f6 58%, #38bdf8 100%);
    box-shadow: 0 4px 14px rgba(96, 165, 250, 0.30), inset 0 1px 0 rgba(255, 255, 255, 0.30);
    flex-shrink: 0;
}}

.ss-nav-wordmark {{
    font-family: var(--ss-font-display);
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #ffffff;
    line-height: 1;
}}

.ss-nav-sub {{
    display: block;
    font-family: var(--ss-font-body);
    font-size: 0.60rem;
    font-weight: 600;
    letter-spacing: 0.10em;
    text-transform: uppercase;
    color: var(--ss-cyan-bright);
    margin-top: 1px;
    opacity: 0.8;
}}

/* Navbar links — plain text buttons, no pill styling */
section[data-testid="stMain"] .st-key-ss_nav_links div[data-testid="stHorizontalBlock"] {{
    justify-content: center !important;
    gap: 0.25rem !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button {{
    background: transparent !important;
    border: 1px solid rgba(173, 204, 255, 0.14) !important;
    border-radius: var(--ss-radius-md) !important;
    padding: 0.42rem 0.8rem !important;
    min-height: 34px !important;
    box-shadow: none !important;
    color: #b8c7e0 !important;
    font-family: var(--ss-font-body) !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button:hover {{
    border-color: rgba(125, 211, 252, 0.45) !important;
    color: #ffffff !important;
    background: rgba(148, 163, 184, 0.06) !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button[kind="primary"] {{
    background: rgba(139, 92, 246, 0.12) !important;
    border-color: rgba(167, 139, 250, 0.35) !important;
    color: #ffffff !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_links .stButton > button[kind="primary"]:hover {{
    background: rgba(139, 92, 246, 0.20) !important;
}}

/* Navbar CTA — single restrained button */
section[data-testid="stMain"] .st-key-ss_nav_cta .stButton > button {{
    background: #ffffff !important;
    color: #071029 !important;
    border: none !important;
    border-radius: var(--ss-radius-md) !important;
    padding: 0.45rem 1.1rem !important;
    min-height: 36px !important;
    font-family: var(--ss-font-display) !important;
    font-size: 0.85rem !important;
    font-weight: 700 !important;
    box-shadow: 0 6px 16px rgba(56, 189, 248, 0.18) !important;
    transition: all 0.2s ease !important;
}}

section[data-testid="stMain"] .st-key-ss_nav_cta .stButton > button:hover {{
    background: #f1f5f9 !important;
    transform: translateY(-1px) !important;
}}

/* Hero CTA row — restrained buttons */
section[data-testid="stMain"] .st-key-ss_hero_ctas .stButton > button {{
    white-space: nowrap !important;
    padding: 0.55rem 1.1rem !important;
    border-radius: var(--ss-radius-md) !important;
}}

/* ---------- Global Button System ---------- */
section[data-testid="stMain"] .stButton > button[kind="primary"] {{
    background: rgba(139, 92, 246, 0.14) !important;
    color: #ffffff !important;
    border: 1px solid rgba(167, 139, 250, 0.30) !important;
    border-radius: var(--ss-radius-md) !important;
    padding: 0.6rem 1.25rem !important;
    font-family: var(--ss-font-display) !important;
    font-size: 0.88rem !important;
    font-weight: 700 !important;
    box-shadow: 0 8px 20px rgba(56, 189, 248, 0.18), inset 0 1px 0 rgba(255, 255, 255, 0.10) !important;
    transition: all 0.2s ease !important;
}}

section[data-testid="stMain"] .stButton > button[kind="primary"]:hover {{
    background: rgba(139, 92, 246, 0.22) !important;
    transform: translateY(-1px) !important;
}}

section[data-testid="stMain"] .stButton > button[kind="secondary"] {{
    background: rgba(14, 24, 54, 0.50) !important;
    color: #b8c7e0 !important;
    border: 1px solid rgba(173, 204, 255, 0.18) !important;
    border-radius: var(--ss-radius-md) !important;
    padding: 0.6rem 1.15rem !important;
    font-family: var(--ss-font-display) !important;
    font-size: 0.86rem !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
}}

section[data-testid="stMain"] .stButton > button[kind="secondary"]:hover {{
    background: rgba(28, 46, 98, 0.62) !important;
    border-color: rgba(125, 211, 252, 0.40) !important;
    color: #ffffff !important;
    transform: translateY(-1px) !important;
}}

/* Analyzer action button — restrained */
.st-key-ss_analyse_btn .stButton > button[kind="primary"] {{
    background: rgba(139, 92, 246, 0.16) !important;
    color: #ffffff !important;
    border: 1px solid rgba(167, 139, 250, 0.30) !important;
    box-shadow: 0 8px 20px rgba(59, 130, 246, 0.20), inset 0 1px 0 rgba(255, 255, 255, 0.10) !important;
}}

.st-key-ss_analyse_btn .stButton > button[kind="primary"]:hover {{
    background: rgba(139, 92, 246, 0.24) !important;
    box-shadow: 0 12px 28px rgba(56, 189, 248, 0.24), inset 0 1px 0 rgba(255, 255, 255, 0.12) !important;
}}

/* ---------- Reusable Typography & Simple Labels ---------- */
.ss-eyebrow {{
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.32rem 0.8rem;
    border-radius: var(--ss-radius-md);
    background: rgba(139, 92, 246, 0.10);
    border: 1px solid rgba(196, 181, 253, 0.22);
    color: #ddd6fe;
    font-family: var(--ss-font-display);
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 1rem;
}}

.ss-eyebrow-dot {{
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #38bdf8;
    box-shadow: 0 0 8px rgba(56, 189, 248, 0.8);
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
    gap: 0.32rem;
    padding: 0.22rem 0.62rem;
    border-radius: var(--ss-radius-md);
    font-family: var(--ss-font-display);
    font-size: 0.66rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    white-space: nowrap;
    border: 1px solid transparent;
}}

.ss-pill-cyan {{
    color: #bae6fd;
    background: rgba(14, 165, 233, 0.10);
    border-color: rgba(56, 189, 248, 0.22);
}}

.ss-pill-violet {{
    color: #ddd6fe;
    background: rgba(139, 92, 246, 0.10);
    border-color: rgba(167, 139, 250, 0.22);
}}

.ss-pill-glass {{
    color: #cbd5e1;
    background: rgba(148, 163, 184, 0.08);
    border-color: rgba(148, 163, 184, 0.16);
}}

/* ---------- Hero Section (Homepage) ---------- */
.st-key-ss_home_hero {{
    position: relative;
    padding: 1.6rem 0 2rem 0;
    animation: ssFadeUp 0.6s ease both;
}}

.ss-hero-title-lg {{
    font-family: var(--ss-font-display);
    font-size: clamp(2.2rem, 4.5vw, 3.4rem);
    font-weight: 800;
    line-height: 1.1;
    letter-spacing: -0.03em;
    color: #ffffff;
    margin: 0 0 1rem 0;
}}

.ss-hero-lead {{
    font-family: var(--ss-font-body);
    font-size: clamp(0.95rem, 1.2vw, 1.06rem);
    line-height: 1.7;
    color: #b8c9e8;
    max-width: 520px;
    margin: 0 0 1.4rem 0;
}}

.ss-hero-micro {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.9rem;
    margin-top: 1rem;
    font-size: 0.72rem;
    color: var(--ss-text-muted);
}}

.ss-hero-micro span {{
    display: inline-flex;
    align-items: center;
    gap: 0.32rem;
}}

.ss-hero-visual-wrap {{
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 300px;
}}

.ss-hero-aura {{
    position: absolute;
    width: 70%;
    height: 70%;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(139, 92, 246, 0.18) 0%, rgba(56, 189, 248, 0.12) 45%, transparent 70%);
    filter: blur(30px);
    pointer-events: none;
}}

.ss-hero-art {{
    position: relative;
    width: 100%;
    max-width: 520px;
    object-fit: cover;
    mix-blend-mode: lighten;
    -webkit-mask-image: radial-gradient(ellipse 46% 45% at 50% 50%, #000 38%, rgba(0, 0, 0, 0.72) 62%, transparent 94%);
    mask-image: radial-gradient(ellipse 46% 45% at 50% 50%, #000 38%, rgba(0, 0, 0, 0.72) 62%, transparent 94%);
    filter: drop-shadow(0 18px 40px rgba(56, 189, 248, 0.18));
}}

/* ---------- Compact Subpage Hero ---------- */
.ss-subhero {{
    position: relative;
    overflow: hidden;
    padding: 1.8rem 2rem;
    border-radius: var(--ss-radius-lg);
    background:
        radial-gradient(500px circle at 90% 10%, rgba(139, 92, 246, 0.14), transparent 54%),
        radial-gradient(450px circle at 10% 90%, rgba(56, 189, 248, 0.10), transparent 54%),
        linear-gradient(145deg, rgba(14, 24, 56, 0.78), rgba(7, 13, 33, 0.84));
    border: 1px solid rgba(173, 204, 255, 0.14);
    backdrop-filter: blur(16px);
    box-shadow: 0 16px 40px rgba(2, 6, 23, 0.40), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    margin: 0.4rem 0 1.6rem 0;
    animation: ssFadeUp 0.5s ease both;
}}

.ss-subhero-title {{
    font-family: var(--ss-font-display);
    font-size: clamp(1.7rem, 2.8vw, 2.4rem);
    font-weight: 800;
    line-height: 1.12;
    letter-spacing: -0.03em;
    color: #ffffff;
    margin: 0 0 0.6rem 0;
}}

.ss-subhero-lead {{
    font-size: 0.96rem;
    line-height: 1.7;
    color: #b8c9e8;
    max-width: 640px;
    margin: 0;
}}

/* ---------- Section Headers ---------- */
.ss-sec-head {{
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 1.5rem;
    margin: 2.8rem 0 1.4rem 0;
}}

.ss-sec-head-center {{
    text-align: center;
    max-width: 620px;
    margin: 2.9rem auto 1.8rem auto;
}}

.ss-sec-kicker {{
    font-family: var(--ss-font-display);
    font-size: 0.70rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--ss-cyan-bright);
    margin-bottom: 0.45rem;
}}

.ss-sec-title {{
    font-family: var(--ss-font-display);
    font-size: clamp(1.55rem, 2.5vw, 2.2rem);
    font-weight: 800;
    line-height: 1.16;
    letter-spacing: -0.025em;
    color: #ffffff;
    margin: 0;
}}

.ss-sec-desc {{
    font-size: 0.90rem;
    line-height: 1.7;
    color: var(--ss-text-secondary);
    max-width: 420px;
    margin: 0;
}}

.ss-sec-head-center .ss-sec-desc {{
    max-width: 560px;
    margin: 0.6rem auto 0 auto;
}}

/* ---------- Feature Showcase Grid ---------- */
.ss-showcase-grid {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.1rem;
    align-items: stretch;
    margin-top: 0.5rem;
}}

.ss-feature-card {{
    position: relative;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    padding: 1.5rem 1.45rem 1.35rem 1.45rem;
    border-radius: var(--ss-radius-lg);
    background: linear-gradient(160deg, rgba(16, 29, 68, 0.70), rgba(8, 15, 38, 0.82));
    border: 1px solid rgba(173, 204, 255, 0.12);
    backdrop-filter: blur(12px);
    box-shadow: 0 12px 28px rgba(2, 6, 23, 0.34), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}}

.ss-feature-card:hover {{
    transform: none;
    border-color: rgba(125, 211, 252, 0.30);
    box-shadow: 0 16px 36px rgba(2, 6, 23, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.10);
}}

/* Center Spotlight Card */
.ss-feature-card-featured {{
    transform: none;
    background: linear-gradient(160deg, rgba(24, 52, 126, 0.72), rgba(11, 23, 62, 0.84));
    border: 1px solid rgba(125, 211, 252, 0.28);
    box-shadow: 0 16px 34px rgba(14, 165, 233, 0.14), inset 0 1px 0 rgba(255, 255, 255, 0.10);
}}

.ss-feature-card-featured:hover {{
    transform: none;
    border-color: rgba(186, 230, 253, 0.42);
    box-shadow: 0 20px 40px rgba(56, 189, 248, 0.18);
}}

.ss-card-art-frame {{
    width: 100%;
    height: 150px;
    border-radius: var(--ss-radius-md);
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    background: radial-gradient(circle at 50% 48%, rgba(56, 189, 248, 0.08), rgba(5, 11, 28, 0.90));
    border: 1px solid rgba(173, 204, 255, 0.10);
    margin-bottom: 1rem;
}}

.ss-card-art-frame img {{
    width: 100%;
    height: 100%;
    object-fit: contain;
    mix-blend-mode: lighten;
    transition: transform 0.35s ease;
}}

.ss-feature-card:hover .ss-card-art-frame img {{
    transform: scale(1.04);
}}

.ss-feature-title {{
    font-family: var(--ss-font-display);
    font-size: 1.15rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: #ffffff;
    margin: 0 0 0.5rem 0;
}}

.ss-feature-desc {{
    font-size: 0.86rem;
    line-height: 1.6;
    color: var(--ss-text-secondary);
    margin: 0 0 1rem 0;
    flex-grow: 1;
}}

.ss-card-footer-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-top: 0.7rem;
    border-top: 1px solid rgba(173, 204, 255, 0.08);
}}

.ss-circle-arrow {{
    width: 30px;
    height: 30px;
    border-radius: var(--ss-radius-md);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.14);
    color: #e0f2fe;
    font-size: 0.85rem;
    transition: all 0.2s ease;
}}

.ss-feature-card:hover .ss-circle-arrow {{
    background: rgba(56, 189, 248, 0.14);
    border-color: rgba(125, 211, 252, 0.40);
}}

/* ---------- Split Storytelling Band (Ref 2 inspired) ---------- */
.ss-split-band {{
    padding: 2rem 2rem;
    border-radius: var(--ss-radius-lg);
    background:
        radial-gradient(560px circle at 84% 50%, rgba(56, 189, 248, 0.10), transparent 56%),
        radial-gradient(430px circle at 12% 20%, rgba(139, 92, 246, 0.10), transparent 54%),
        linear-gradient(145deg, rgba(11, 20, 48, 0.70), rgba(6, 12, 30, 0.80));
    border: 1px solid rgba(173, 204, 255, 0.12);
    backdrop-filter: blur(14px);
    box-shadow: 0 16px 40px rgba(2, 6, 23, 0.38);
    margin: 2.2rem 0 1.2rem 0;
}}

.ss-split-grid {{
    display: grid;
    grid-template-columns: 1.05fr 0.95fr;
    gap: 2rem;
    align-items: center;
}}

.ss-split-title {{
    font-family: var(--ss-font-display);
    font-size: clamp(1.55rem, 2.4vw, 2.1rem);
    font-weight: 800;
    line-height: 1.16;
    letter-spacing: -0.025em;
    color: #ffffff;
    margin: 0 0 0.9rem 0;
}}

.ss-split-body {{
    font-size: 0.92rem;
    line-height: 1.72;
    color: #b8c9e8;
    margin: 0 0 0.9rem 0;
}}

.ss-split-visual-wrap {{
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
}}

.ss-split-visual {{
    width: 100%;
    max-width: 420px;
    object-fit: cover;
    mix-blend-mode: lighten;
    -webkit-mask-image: radial-gradient(ellipse 46% 46% at 50% 50%, #000 44%, rgba(0, 0, 0, 0.70) 68%, transparent 95%);
    mask-image: radial-gradient(ellipse 46% 46% at 50% 50%, #000 44%, rgba(0, 0, 0, 0.70) 68%, transparent 95%);
    filter: drop-shadow(0 16px 32px rgba(56, 189, 248, 0.18));
}}

/* ---------- Grids & Cards ---------- */
.ss-grid-2 {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.1rem;
}}

.ss-grid-3 {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.05rem;
}}

.ss-glass-card {{
    position: relative;
    overflow: hidden;
    padding: 1.45rem 1.5rem;
    border-radius: var(--ss-radius-lg);
    background: linear-gradient(155deg, rgba(16, 28, 64, 0.60), rgba(8, 15, 36, 0.76));
    border: 1px solid rgba(173, 204, 255, 0.12);
    backdrop-filter: blur(12px);
    box-shadow: 0 12px 28px rgba(2, 6, 23, 0.30), inset 0 1px 0 rgba(255, 255, 255, 0.05);
    transition: border-color 0.2s ease;
    height: 100%;
}}

.ss-glass-card:hover {{
    transform: none;
    border-color: rgba(125, 211, 252, 0.28);
}}

.ss-glass-card-accent {{
    background: linear-gradient(155deg, rgba(24, 36, 82, 0.66), rgba(9, 17, 44, 0.78));
    border: 1px solid rgba(167, 139, 250, 0.24);
}}

.ss-step-badge {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 30px;
    height: 30px;
    border-radius: var(--ss-radius-md);
    font-family: var(--ss-font-mono);
    font-size: 0.74rem;
    font-weight: 600;
    color: #ffffff;
    background: linear-gradient(135deg, #8b5cf6 0%, #3b82f6 55%, #06b6d4 100%);
    box-shadow: 0 4px 12px rgba(59, 130, 246, 0.22);
    margin-bottom: 0.85rem;
}}

.ss-card-h3 {{
    font-family: var(--ss-font-display);
    font-size: 1.04rem;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.015em;
    margin: 0 0 0.45rem 0;
}}

.ss-card-p {{
    font-size: 0.86rem;
    line-height: 1.64;
    color: var(--ss-text-secondary);
    margin: 0;
}}}}

.ss-glass-card-accent {{
    background:
        radial-gradient(380px circle at 92% 10%, rgba(139, 92, 246, 0.24), transparent 58%),
        radial-gradient(320px circle at 10% 90%, rgba(56, 189, 248, 0.18), transparent 58%),
        linear-gradient(155deg, rgba(20, 34, 78, 0.80), rgba(9, 17, 44, 0.88));
    border: 1px solid rgba(167, 139, 250, 0.38);
}}

/* ---------- Closing CTA Banner ---------- */
.st-key-ss_closing_cta {{
    position: relative;
    overflow: hidden;
    padding: 1.8rem 2rem !important;
    margin: 2.6rem 0 1.2rem 0 !important;
    border-radius: var(--ss-radius-lg) !important;
    background:
        radial-gradient(480px circle at 85% 20%, rgba(139, 92, 246, 0.16), transparent 55%),
        radial-gradient(430px circle at 15% 85%, rgba(56, 189, 248, 0.12), transparent 55%),
        linear-gradient(135deg, rgba(17, 30, 68, 0.76), rgba(9, 17, 42, 0.86)) !important;
    border: 1px solid rgba(167, 139, 250, 0.20) !important;
    backdrop-filter: blur(16px) !important;
    box-shadow: 0 18px 42px rgba(2, 6, 23, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.08) !important;
}}

.ss-cta-banner-title {{
    font-family: var(--ss-font-display);
    font-size: clamp(1.4rem, 2.2vw, 1.9rem);
    font-weight: 800;
    letter-spacing: -0.025em;
    color: #ffffff;
    margin: 0 0 0.4rem 0;
}}

.ss-cta-banner-sub {{
    font-size: 0.88rem;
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

/* ---------- Text Analyzer Workspace ---------- */
div[data-testid="stVerticalBlockBorderWrapper"] {{
    background: linear-gradient(155deg, rgba(14, 24, 56, 0.66), rgba(7, 13, 33, 0.80)) !important;
    border: 1px solid rgba(173, 204, 255, 0.14) !important;
    border-radius: var(--ss-radius-lg) !important;
    padding: 1.35rem 1.4rem !important;
    backdrop-filter: blur(16px) !important;
    box-shadow: 0 16px 38px rgba(2, 6, 23, 0.38), inset 0 1px 0 rgba(255, 255, 255, 0.06) !important;
}}

.ss-panel-head {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.8rem;
    margin-bottom: 0.9rem;
}}

.ss-panel-title {{
    font-family: var(--ss-font-display);
    font-size: 1.04rem;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.015em;
    margin: 0;
}}

.ss-panel-sub {{
    font-size: 0.78rem;
    color: var(--ss-text-secondary);
    margin: 0.12rem 0 0 0;
}}

div[data-testid="stTextArea"] textarea {{
    background: rgba(4, 9, 24, 0.72) !important;
    border: 1px solid rgba(173, 204, 255, 0.18) !important;
    border-radius: var(--ss-radius-md) !important;
    color: #f1f5f9 !important;
    font-family: var(--ss-font-body) !important;
    font-size: 0.92rem !important;
    line-height: 1.72 !important;
    padding: 1rem 1.15rem !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
}}

div[data-testid="stTextArea"] textarea::placeholder {{
    color: #6b7fa4 !important;
}}

div[data-testid="stTextArea"] textarea:focus {{
    border-color: #38bdf8 !important;
    box-shadow:
        0 0 0 3px rgba(56, 189, 248, 0.14),
        0 0 20px rgba(139, 92, 246, 0.14) !important;
    outline: none !important;
}}

.ss-counter-grid {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.6rem;
    margin: 0.85rem 0 0.5rem 0;
}}

.ss-counter-pill {{
    padding: 0.62rem 0.55rem;
    border-radius: var(--ss-radius-md);
    background: rgba(5, 11, 28, 0.62);
    border: 1px solid rgba(173, 204, 255, 0.12);
    text-align: center;
}}

.ss-counter-value {{
    font-family: var(--ss-font-mono);
    font-size: 1.04rem;
    font-weight: 600;
    color: #f8fafc;
    line-height: 1.2;
}}

.ss-counter-name {{
    font-family: var(--ss-font-display);
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--ss-text-muted);
    margin-top: 0.2rem;
}}

.ss-hint-line {{
    font-size: 0.74rem;
    color: var(--ss-text-muted);
    margin: 0.12rem 0 0.95rem 0;
}}

.ss-hint-line code {{
    font-family: var(--ss-font-mono);
    font-size: 0.69rem;
    padding: 0.1rem 0.38rem;
    border-radius: 5px;
    background: rgba(56, 189, 248, 0.10);
    border: 1px solid rgba(56, 189, 248, 0.18);
    color: #bae6fd;
}}

/* ---------- Results Area: AI Likelihood & Slop Score ---------- */
.ss-prob-card {{
    display: flex;
    align-items: center;
    gap: 1.1rem;
    padding: 1.1rem 1.2rem;
    border-radius: var(--ss-radius-lg);
    background: rgba(5, 11, 28, 0.68);
    border: 1px solid rgba(167, 139, 250, 0.18);
    margin-bottom: 0.95rem;
}}

.ss-gauge-ring {{
    position: relative;
    width: 80px;
    height: 80px;
    border-radius: 50%;
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    background: conic-gradient(from 220deg, rgba(139, 92, 246, 0.30) 0deg, rgba(56, 189, 248, 0.30) 95deg, rgba(148, 163, 184, 0.10) 95deg 360deg);
}}

.ss-gauge-inner {{
    width: 64px;
    height: 64px;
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
    font-size: 1.05rem;
    font-weight: 600;
    color: #e2e8f0;
    line-height: 1;
}}

.ss-gauge-cap {{
    font-size: 0.52rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--ss-text-muted);
    margin-top: 2px;
}}

.ss-prob-title {{
    font-family: var(--ss-font-display);
    font-size: 0.94rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0 0 0.2rem 0;
}}

.ss-prob-desc {{
    font-size: 0.78rem;
    line-height: 1.5;
    color: var(--ss-text-secondary);
    margin: 0;
}}

.ss-indicators-grid {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.6rem;
    margin-top: 0.45rem;
}}

.ss-indicator-card {{
    padding: 0.78rem 0.85rem;
    border-radius: var(--ss-radius-md);
    background: rgba(6, 12, 30, 0.66);
    border: 1px solid rgba(173, 204, 255, 0.11);
}}

.ss-indicator-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.4rem;
    margin-bottom: 0.4rem;
}}

.ss-indicator-label {{
    font-family: var(--ss-font-display);
    font-size: 0.74rem;
    font-weight: 600;
    color: #dbeafe;
}}

.ss-indicator-status {{
    font-family: var(--ss-font-mono);
    font-size: 0.66rem;
    color: var(--ss-text-muted);
}}

.ss-indicator-track {{
    height: 4px;
    border-radius: var(--ss-radius-sm);
    background: rgba(148, 163, 184, 0.12);
    overflow: hidden;
}}

.ss-indicator-fill {{
    height: 100%;
    border-radius: var(--ss-radius-sm);
}}

.ss-pending-box {{
    padding: 0.9rem 1rem;
    border-radius: var(--ss-radius-md);
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.10), rgba(14, 165, 233, 0.08));
    border: 1px solid rgba(125, 211, 252, 0.22);
    margin-bottom: 0.85rem;
}}

.ss-pending-box h4 {{
    font-family: var(--ss-font-display);
    font-size: 0.88rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0 0 0.22rem 0;
}}

.ss-pending-box p {{
    font-size: 0.78rem;
    line-height: 1.54;
    color: #cbd8f0;
    margin: 0;
}}

.ss-preview-box {{
    padding: 0.8rem 0.9rem;
    border-radius: var(--ss-radius-md);
    background: rgba(4, 9, 24, 0.72);
    border: 1px solid rgba(173, 204, 255, 0.12);
    font-size: 0.78rem;
    line-height: 1.6;
    color: #cbd8f0;
    white-space: pre-wrap;
    word-break: break-word;
    margin-top: 0.4rem;
}}

.ss-warn-box {{
    padding: 0.78rem 0.95rem;
    border-radius: var(--ss-radius-md);
    background: rgba(245, 158, 11, 0.10);
    border: 1px solid rgba(251, 191, 36, 0.26);
    color: #fde68a;
    font-size: 0.82rem;
    margin-top: 0.65rem;
}}

.ss-subsection-label {{
    font-family: var(--ss-font-display);
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.10em;
    text-transform: uppercase;
    color: var(--ss-text-muted);
    margin: 0.85rem 0 0.22rem 0;
}}

/* ---------- Code Tree Block ---------- */
.ss-code-tree {{
    font-family: var(--ss-font-mono);
    font-size: 0.76rem;
    line-height: 1.7;
    color: #d6e4ff;
    background: rgba(4, 9, 24, 0.72);
    border: 1px solid rgba(173, 204, 255, 0.14);
    border-radius: var(--ss-radius-lg);
    padding: 1.1rem 1.25rem;
    overflow-x: auto;
    white-space: pre;
    margin: 0;
}}

/* ---------- Footer ---------- */
.ss-footer-wrap {{
    margin-top: 3rem;
    padding-top: 1.5rem;
    border-top: 1px solid rgba(173, 204, 255, 0.10);
}}

.ss-footer-brand {{
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    margin-bottom: 0.5rem;
}}

.ss-footer-desc {{
    font-size: 0.82rem;
    line-height: 1.6;
    color: var(--ss-text-muted);
    max-width: 320px;
    margin: 0;
}}

.ss-footer-col-title {{
    font-family: var(--ss-font-display);
    font-size: 0.70rem;
    font-weight: 700;
    letter-spacing: 0.10em;
    text-transform: uppercase;
    color: #dce8ff;
    margin-bottom: 0.5rem;
}}

.ss-footer-bottom {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.8rem;
    margin-top: 1.2rem;
    padding-top: 1rem;
    border-top: 1px solid rgba(173, 204, 255, 0.06);
    font-size: 0.74rem;
    color: var(--ss-text-muted);
}}

section[data-testid="stMain"] .st-key-ss_footer_links .stButton > button {{
    background: transparent !important;
    border: none !important;
    border-radius: var(--ss-radius-sm) !important;
    padding: 0.22rem 0 !important;
    min-height: auto !important;
    box-shadow: none !important;
    backdrop-filter: none !important;
    color: var(--ss-text-secondary) !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    justify-content: flex-start !important;
    text-align: left !important;
    transition: all 0.2s ease !important;
}}

section[data-testid="stMain"] .st-key-ss_footer_links .stButton > button:hover {{
    background: transparent !important;
    color: #7dd3fc !important;
    transform: translateX(2px) !important;
}}

/* ---------- Responsive ---------- */
@media (max-width: 1024px) {{
    .block-container {{
        padding-left: 1.15rem !important;
        padding-right: 1.15rem !important;
    }}
    .ss-showcase-grid, .ss-grid-2, .ss-grid-3, .ss-indicators-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    }}
    .ss-split-grid {{
        grid-template-columns: 1fr !important;
    }}
    .ss-counter-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    }}
    .ss-prob-card {{
        flex-direction: column;
        align-items: flex-start !important;
    }}
}}

@media (max-width: 720px) {{
    .block-container {{
        padding-top: 0.7rem !important;
        padding-left: 0.75rem !important;
        padding-right: 0.75rem !important;
    }}
    .st-key-ss_navbar {{
        border-radius: 16px !important;
        padding: 0.8rem 0.85rem !important;
    }}
    .st-key-ss_navbar div[data-testid="stHorizontalBlock"] {{
        gap: 0.5rem !important;
    }}
    .ss-nav-brand {{
        padding-bottom: 0.5rem;
        margin-bottom: 0.15rem;
        width: 100%;
        border-bottom: 1px solid rgba(173, 204, 255, 0.10);
    }}
    .ss-showcase-grid, .ss-grid-2, .ss-grid-3, .ss-indicators-grid {{
        grid-template-columns: 1fr !important;
    }}
    .ss-counter-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    }}
    .ss-split-band, .st-key-ss_closing_cta {{
        padding: 1.4rem 1.1rem !important;
    }}
    .ss-sec-head {{
        flex-direction: column;
        align-items: flex-start;
        gap: 0.6rem;
        margin-top: 2.2rem;
    }}
    .ss-hero-visual-wrap {{
        min-height: 220px;
    }}
    .ss-subhero {{
        padding: 1.4rem 1rem !important;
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
