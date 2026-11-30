import unittest

from rust_dictcomp import squares


class SquaresTests(unittest.TestCase):
    def test_matches_comprehension(self) -> None:
        for n in (0, 1, 5):
            self.assertEqual(squares(n), {i: i * i for i in range(n)})

    def test_upper_bound(self) -> None:
        result = squares(100_000)
        self.assertEqual(len(result), 100_000)
        self.assertEqual(result[99_999], 99_999**2)

    def test_rejects_out_of_range(self) -> None:
        for n in (-1, 100_001):
            with self.assertRaises(ValueError):
                squares(n)
        with self.assertRaises(OverflowError):
            squares(2**100)

    def test_rejects_expression_string(self) -> None:
        with self.assertRaises(TypeError):
            squares("1 + 2")  # type: ignore[arg-type]  # Test runtime rejection.
