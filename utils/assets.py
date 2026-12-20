"""Cached image asset loader for embedding bespoke visuals into HTML/CSS."""

import base64
from pathlib import Path

import streamlit as st

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


@st.cache_data(show_spinner=False)
def get_image_data_uri(filename: str) -> str | None:
    """Return a base64 data URI for an image inside assets/, or None if missing."""
    path = ASSETS_DIR / filename
    if not path.is_file():
        return None

    suffix = path.suffix.lower()
    mime_map = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
        ".svg": "image/svg+xml",
    }
    mime_type = mime_map.get(suffix, "image/png")
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"
