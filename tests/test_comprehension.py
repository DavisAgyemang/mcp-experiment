import unittest
from itertools import repeat

from rust_comprehension import list_comprehension


class ComprehensionTests(unittest.TestCase):
    def test_filter_before_transform(self) -> None:
        result = list_comprehension(iter([2, 0, 4]), lambda x: 8 // x, bool)
        self.assertEqual(result, [4, 2])

    def test_without_filter(self) -> None:
        self.assertEqual(list_comprehension(range(3), str), ['0', '1', '2'])

    def test_rejects_expression_strings(self) -> None:
        with self.assertRaises(TypeError):
            list_comprehension([], 'x + 1')  # type: ignore[arg-type]  # Test runtime rejection.

    def test_propagates_callback_error(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            list_comprehension([0], lambda x: 1 / x)

    def test_bounds_even_filtered_input(self) -> None:
        with self.assertRaisesRegex(ValueError, 'exceeds'):
            list_comprehension(repeat(False), str, bool)
