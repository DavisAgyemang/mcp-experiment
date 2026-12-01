import unittest
from pathlib import Path


class FlowerPageTest(unittest.TestCase):
    def test_page_includes_roses(self) -> None:
        page = Path(__file__).with_name("flowers.html").read_text(encoding="utf-8")
        self.assertIn("<h2>Roses</h2>", page)
