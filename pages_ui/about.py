"""About page explaining SlopShield's mission and AI content vs. AI slop."""

from components.footer import render_footer
from components.hero import render_hero
from styles.theme import render_html
from utils.assets import get_image_data_uri


def render_about() -> None:
    """Render the SlopShield About page."""
    neural_uri = get_image_data_uri("neural_text_prism.jpg")
    neural_img = (
        f'<img class="ss-split-visual" src="{neural_uri}" alt="Holographic neural intelligence sphere"/>'
        if neural_uri
        else ""
    )

    render_hero(
        eyebrow="About SlopShield",
        title_prefix="Purpose-Built for ",
        title_highlight="Authentic Communication.",
        subtitle=(
            "SlopShield exists to help readers, writers, and educators distinguish "
            "meaningful ideas from mass-produced synthetic noise — clearly, calmly, "
            "and without black-box hype."
        ),
    )

    # ---------- Mission Split Section ----------
    render_html(
        f"""
        <section class="ss-split-band" style="margin-top: 0.6rem;">
            <div class="ss-split-grid">
                <div>
                    <div class="ss-sec-kicker">Our Purpose</div>
                    <h2 class="ss-split-title">
                        Why the Web Needs <span class="ss-gradient-cyan">SlopShield</span>
                    </h2>
                    <p class="ss-split-body">
                        As generative models make publishing effortless, articles, emails,
                        and reports are increasingly flooded with polished yet hollow filler.
                        The real problem is rarely technology itself — it is unexamined,
                        low-effort text that wastes human attention.
                    </p>
                    <p class="ss-split-body" style="margin-bottom: 0;">
                        SlopShield is being engineered as a transparent inspection workspace
                        that surfaces explainable writing signals alongside probabilistic AI
                        cues, keeping human judgment firmly in charge.
                    </p>
                </div>
                <div class="ss-split-visual-wrap">
                    {neural_img}
                </div>
            </div>
        </section>
        """
    )

    # ---------- Core Distinction: AI-Generated Content vs AI Slop ----------
    render_html(
        """
        <div class="ss-sec-head-center">
            <div class="ss-sec-kicker">Key Distinction</div>
            <h2 class="ss-sec-title">AI-Generated Content vs. <span class="ss-gradient-accent">AI Slop</span></h2>
            <p class="ss-sec-desc">
                The two are not the same. Understanding the difference is central to how
                SlopShield approaches text analysis.
            </p>
        </div>
        <div class="ss-grid-2">
            <div class="ss-glass-card">
                <span style="font-size:0.72rem; font-weight:700; letter-spacing:0.10em; text-transform:uppercase; color:#38bdf8; margin-bottom:0.9rem; display:block;">Helpful When Intentional</span>
                <h3 class="ss-card-h3">AI-Generated Content</h3>
                <p class="ss-card-p">
                    Text drafted or assisted by an AI model with clear direction, real
                    context, and human editing. Origin alone does not make writing bad.
                </p>
                <ul class="ss-compare-list">
                    <li>Guided by specific facts, domain knowledge, or original outlines.</li>
                    <li>Reviewed, tightened, and fact-checked by a human author.</li>
                    <li>Varied sentence rhythm that respects the reader's time.</li>
                    <li>Serves a clear purpose — summarizing, explaining, or accelerating drafts.</li>
                </ul>
            </div>
            <div class="ss-glass-card ss-glass-card-accent">
                <span style="font-size:0.72rem; font-weight:700; letter-spacing:0.10em; text-transform:uppercase; color:#8b5cf6; margin-bottom:0.9rem; display:block;">Low-Value Noise</span>
                <h3 class="ss-card-h3">AI Slop</h3>
                <p class="ss-card-p">
                    Unedited, mass-produced synthetic text optimized for volume instead of
                    substance — smooth on the surface, empty underneath.
                </p>
                <ul class="ss-compare-list">
                    <li>Relies on repetitive templates, cliché openers, and generic transitions.</li>
                    <li>Dense with vague buzzwords while offering little concrete insight.</li>
                    <li>Uniform paragraph structure and predictable, flat tone throughout.</li>
                    <li>Published without thoughtful verification, voice, or editorial care.</li>
                </ul>
            </div>
        </div>
        """
    )

    # ---------- Roadmap ----------
    render_html(
        """
        <div class="ss-sec-head">
            <div>
                <div class="ss-sec-kicker">Build Roadmap</div>
                <h2 class="ss-sec-title">Phased <span class="ss-gradient-cyan">Engineering</span></h2>
            </div>
            <p class="ss-sec-desc">
                A modular rollout ensuring strong design foundations before attaching ML inference.
            </p>
        </div>
        <div class="ss-grid-3">
            <div class="ss-glass-card">
                <span style="font-size:0.72rem; font-weight:700; letter-spacing:0.10em; text-transform:uppercase; color:#38bdf8; margin-bottom:0.85rem; display:block;">Complete</span>
                <h3 class="ss-card-h3">Phase 1 · Frontend Experience</h3>
                <p class="ss-card-p">
                    Unified midnight-navy design system, custom 3D visuals, top navigation,
                    homepage, Text Analyzer workspace, and honest empty states.
                </p>
            </div>
            <div class="ss-glass-card">
                <span style="font-size:0.72rem; font-weight:700; letter-spacing:0.10em; text-transform:uppercase; color:#8b5cf6; margin-bottom:0.85rem; display:block;">Complete</span>
                <h3 class="ss-card-h3">Phase 2 · ML Detection Engine</h3>
                <p class="ss-card-p">
                    Trained TF-IDF + Linear SVM model classifies AI authorship likelihood.
                    Independent slop analyzer scores repetition, filler, structure,
                    and vocabulary diversity.
                </p>
            </div>
            <div class="ss-glass-card">
                <span style="font-size:0.72rem; font-weight:700; letter-spacing:0.10em; text-transform:uppercase; color:#cbd5e1; margin-bottom:0.85rem; display:block;">Planned</span>
                <h3 class="ss-card-h3">Phase 3 · History &amp; Reports</h3>
                <p class="ss-card-p">
                    Optional session comparison, highlighted passage cues, and exportable
                    analysis summaries.
                </p>
            </div>
        </div>
        """
    )

    # ---------- Architecture ----------
    render_html(
        """
        <div class="ss-sec-head">
            <div>
                <div class="ss-sec-kicker">Codebase</div>
                <h2 class="ss-sec-title">Modular <span class="ss-gradient-accent">Architecture</span></h2>
            </div>
            <p class="ss-sec-desc">
                Clean, beginner-friendly folders ready for ML integration.
            </p>
        </div>
        """
    )

    render_html(
        """<pre class="ss-code-tree">SlopShield/
├── app.py                     # Entry point &amp; page routing
├── requirements.txt           # Project dependencies
├── README.md                  # Setup &amp; launch instructions
├── .gitignore                 # Ignore cache &amp; local env files
├── .streamlit/config.toml     # Native dark theme defaults
├── assets/                    # Bespoke 3D AI visual assets
├── styles/
│   ├── design_system.py       # Shared color, font &amp; radius tokens
│   └── theme.py               # Global CSS &amp; safe HTML renderer
├── components/
│   ├── navbar.py              # Unified top navigation bar
│   ├── hero.py                # Consistent interior hero banner
│   ├── analysis_panel.py      # AI probability &amp; slop indicator states
│   └── footer.py              # Shared modern footer
├── pages_ui/
│   ├── dashboard.py           # Flagship Homepage
│   ├── analyzer.py            # Text Analyzer workspace
│   └── about.py               # Mission &amp; AI content vs. AI slop
└── utils/
    ├── assets.py              # Cached base64 image loader
    └── text_metrics.py        # Real word, char &amp; paragraph counts</pre>""",
        preserve_indent=True,
    )

    render_footer()
