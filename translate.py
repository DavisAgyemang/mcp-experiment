"""Translate English text to Spanish using Google's online translation service."""

import argparse
import sys

from deep_translator import GoogleTranslator
from deep_translator.exceptions import BaseError, RequestError, TooManyRequests
from requests.exceptions import RequestException


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", nargs="?", help="English text (defaults to stdin)")
    args = parser.parse_args()
    text = (args.text if args.text is not None else sys.stdin.read()).strip()
    if not text or len(text) > 5000:
        parser.error("provide between 1 and 5000 characters of English text")

    try:
        spanish = GoogleTranslator(source="en", target="es").translate(text)
    except (BaseError, RequestError, TooManyRequests, RequestException) as error:
        print(f"Translation failed: {error}", file=sys.stderr)
        return 1

    print(spanish)
    return 0


if __name__ == "__main__":
    sys.exit(main())
