"""Normalize labels for comparison."""

from unicodedata import normalize


def normalize_label(label: str) -> str:
    """Apply NFKC, trim and collapse whitespace, then casefold."""
    if not isinstance(label, str):
        raise TypeError("label must be a string")

    return " ".join(normalize("NFKC", label).split()).casefold()
