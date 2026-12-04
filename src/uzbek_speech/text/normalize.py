"""Small, dependency-free normalization helpers for Uzbek text."""

import re

_APOSTROPHE_VARIANTS = str.maketrans({
    "‘": "'",
    "’": "'",
    "ʼ": "'",
    "ʻ": "'",
    "＇": "'",
})


def normalize_uzbek_text(text: str) -> str:
    """Normalize apostrophe variants and collapse whitespace.

    The function intentionally preserves the original letters and scripts. It
    is a text-cleaning primitive, not a transliterator or spell checker.
    """

    if not text or text.isspace():
        return ""

    normalized = text.translate(_APOSTROPHE_VARIANTS)
    return re.sub(r"\s+", " ", normalized).strip()
