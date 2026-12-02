import unittest

from text_cleaner import remove_symbols


class RemoveSymbolsTests(unittest.TestCase):
    def test_removes_punctuation_and_symbols(self) -> None:
        self.assertEqual(remove_symbols("Café—茶 costs €5!🙂"), "Café茶 costs 5")

    def test_preserves_whitespace_letters_digits_and_marks(self) -> None:
        text = "\te\u0301  नमस्ते\n１２३"
        self.assertEqual(remove_symbols(text), text)

    def test_empty_result(self) -> None:
        for text in ("", "$!?+"):
            with self.subTest(text=text):
                self.assertEqual(remove_symbols(text), "")
