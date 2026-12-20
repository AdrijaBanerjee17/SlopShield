"""Pure text metric helpers for SlopShield.

These functions calculate deterministic counts directly from user input.
No AI/ML inference or synthetic scoring is performed here.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class TextMetrics:
    """Real-time counts derived directly from the input text."""

    words: int
    characters: int
    characters_no_spaces: int
    lines: int
    paragraphs: int


def compute_text_metrics(text: str) -> TextMetrics:
    """Compute exact word, character, line, and paragraph counts."""
    if not text:
        return TextMetrics(
            words=0,
            characters=0,
            characters_no_spaces=0,
            lines=0,
            paragraphs=0,
        )

    words = len(text.split())
    characters = len(text)
    characters_no_spaces = len("".join(text.split()))
    lines = len(text.splitlines()) or 1
    paragraphs = len([block for block in text.split("\n\n") if block.strip()])
    if paragraphs == 0 and text.strip():
        paragraphs = 1

    return TextMetrics(
        words=words,
        characters=characters,
        characters_no_spaces=characters_no_spaces,
        lines=lines,
        paragraphs=paragraphs,
    )
