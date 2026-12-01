import unittest

from calculator import calculate, format_result, multiply, parse_expression


class TestCalculate(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(calculate(2, "+", 3), 5)
        self.assertEqual(calculate(10, "-", 4), 6)
        self.assertEqual(calculate(6, "*", 7), 42)
        self.assertEqual(calculate(8, "/", 2), 4)
        self.assertEqual(calculate(10, "%", 3), 1)
        self.assertEqual(calculate(2, "**", 10), 1024)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(1, "/", 0)
        with self.assertRaises(ZeroDivisionError):
            calculate(1, "%", 0)

    def test_unsupported_operator(self):
        with self.assertRaises(ValueError):
            calculate(1, "?", 2)

    def test_multiply_function(self):
        self.assertEqual(multiply(6, 7), 42)
        self.assertEqual(multiply(-2, 3.5), -7.0)
        self.assertEqual(multiply(0, 99), 0)


class TestParseExpression(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_expression(["2", "+", "3.5"]), (2.0, "+", 3.5))

    def test_wrong_token_count(self):
        with self.assertRaises(ValueError):
            parse_expression(["2", "+"])

    def test_non_numeric_operand(self):
        with self.assertRaises(ValueError):
            parse_expression(["two", "+", "3"])


class TestFormatResult(unittest.TestCase):
    def test_whole_number(self):
        self.assertEqual(format_result(5.0), "5")

    def test_fraction(self):
        self.assertEqual(format_result(2.5), "2.5")


if __name__ == "__main__":
    unittest.main()
