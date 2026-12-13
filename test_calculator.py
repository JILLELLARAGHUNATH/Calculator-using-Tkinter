import unittest

from Calculator import safe_calculate


class SafeCalculateTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(safe_calculate("2+3"), 5)

    def test_operator_precedence(self):
        self.assertEqual(safe_calculate("2+3*4"), 14)

    def test_parentheses(self):
        self.assertEqual(safe_calculate("(2+3)*4"), 20)

    def test_unary_and_decimal(self):
        self.assertEqual(safe_calculate("-2.5 + +1"), -1.5)

    def test_division(self):
        self.assertEqual(safe_calculate("7/2"), 3.5)

    def test_modulo(self):
        self.assertEqual(safe_calculate("10%3"), 1)

    def test_power(self):
        self.assertEqual(safe_calculate("2**3"), 8)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            safe_calculate("5/0")

    def test_rejects_code_execution(self):
        with self.assertRaises(ValueError):
            safe_calculate("__import__('os').system('echo unsafe')")

    def test_rejects_names_and_functions(self):
        with self.assertRaises(ValueError):
            safe_calculate("sum([1, 2])")

    def test_rejects_large_exponents(self):
        with self.assertRaises(ValueError):
            safe_calculate("2**100")

    def test_rejects_empty_expression(self):
        with self.assertRaises(ValueError):
            safe_calculate("")


if __name__ == "__main__":
    unittest.main()
