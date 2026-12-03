from collections.abc import Iterable


def print_strings(strings: Iterable[str]) -> None:
    """Print each string on its own line, in input order."""
    for text in strings:
        print(text)
