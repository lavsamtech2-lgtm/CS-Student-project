import unittest
from unittest.mock import patch

from src.calculator import add, calculate, divide, get_number, multiply, subtract


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(4, 3), 7)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(5, 3), 15)

    def test_divide(self):
        self.assertEqual(divide(20, 4), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_calculate_with_valid_operator(self):
        self.assertEqual(calculate(8, "-", 3), 5)

    def test_calculate_with_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(8, "%", 3)

    def test_get_number_retries_after_invalid_input(self):
        with patch("builtins.input", side_effect=["abc", "12.5"]):
            with patch("builtins.print"):
                result = get_number("Enter a number: ")

        self.assertEqual(result, 12.5)


if __name__ == "__main__":
    unittest.main()
