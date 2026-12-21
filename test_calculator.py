import unittest

from calculator import Calculator


class CalculatorTests(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def enter(self, number):
        for digit in number:
            if digit == ".":
                self.calculator.decimal_point()
            else:
                self.calculator.digit(digit)

    def test_arithmetic(self):
        for operator, expected in (("+", "9"), ("−", "3"), ("×", "18"), ("÷", "2")):
            with self.subTest(operator=operator):
                self.calculator.clear()
                self.enter("6")
                self.calculator.choose_operator(operator)
                self.enter("3")
                self.calculator.equals()
                self.assertEqual(self.calculator.display, expected)

    def test_decimals_and_sign(self):
        self.enter("1.2")
        self.calculator.sign()
        self.calculator.choose_operator("+")
        self.enter("0.3")
        self.calculator.equals()
        self.assertEqual(self.calculator.display, "-0.9")

    def test_chaining_and_replacing_operator(self):
        self.enter("2")
        self.calculator.choose_operator("+")
        self.calculator.choose_operator("×")
        self.enter("3")
        self.calculator.choose_operator("+")
        self.enter("4")
        self.calculator.equals()
        self.assertEqual(self.calculator.display, "10")

    def test_division_by_zero_and_recovery(self):
        self.enter("1")
        self.calculator.choose_operator("÷")
        self.enter("0")
        self.calculator.equals()
        self.assertEqual(self.calculator.display, "Error")
        self.enter("7")
        self.assertEqual(self.calculator.display, "7")
        self.calculator.clear()
        self.assertEqual(self.calculator.display, "0")

    def test_result_starts_new_entry(self):
        self.enter("2")
        self.calculator.choose_operator("+")
        self.enter("2")
        self.calculator.equals()
        self.enter("5")
        self.assertEqual(self.calculator.display, "5")


if __name__ == "__main__":
    unittest.main()
