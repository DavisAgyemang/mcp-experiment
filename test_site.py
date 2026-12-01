"""Smoke test for the static flower guide."""

from pathlib import Path
from unittest import TestCase


class FlowerPageTest(TestCase):
    def test_page_links_to_its_stylesheet(self) -> None:
        root = Path(__file__).parent
        page = (root / "index.html").read_text(encoding="utf-8")
        self.assertIn('<link rel="stylesheet" href="styles.css">', page)
        self.assertTrue((root / "styles.css").is_file())
