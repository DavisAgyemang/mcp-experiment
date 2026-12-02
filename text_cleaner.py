"""Unicode-aware text cleaning utilities."""

import unicodedata


def remove_symbols(text: str) -> str:
    """Delete Unicode punctuation and symbol characters without altering spacing."""
    return "".join(
        char for char in text if unicodedata.category(char)[0] not in {"P", "S"}
    )
