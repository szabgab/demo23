import unittest
from unittest.mock import MagicMock, patch

from calculator import Calculator, CalculatorWindow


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

    def test_trigonometry_in_degrees(self):
        for operation, angle, expected in (
            ("sin", "30", "0.5"),
            ("cos", "60", "0.5"),
            ("tan", "45", "1"),
            ("sin", "90", "1"),
            ("cos", "90", "0"),
            ("tan", "180", "0"),
        ):
            with self.subTest(operation=operation, angle=angle):
                self.calculator.clear()
                self.enter(angle)
                self.calculator.trigonometry(operation)
                self.assertEqual(self.calculator.display, expected)

    def test_trigonometry_in_arithmetic_and_new_entry(self):
        self.enter("2")
        self.calculator.choose_operator("+")
        self.enter("30")
        self.calculator.trigonometry("sin")
        self.calculator.equals()
        self.assertEqual(self.calculator.display, "2.5")
        self.calculator.trigonometry("sin")
        self.enter("7")
        self.assertEqual(self.calculator.display, "7")

    def test_trigonometry_errors_and_recovery(self):
        self.enter("90")
        self.calculator.trigonometry("tan")
        self.assertEqual(self.calculator.display, "Error")
        self.calculator.trigonometry("sin")
        self.assertEqual(self.calculator.display, "Error")
        self.enter("7")
        self.assertEqual(self.calculator.display, "7")

    def test_trigonometry_buttons(self):
        with patch("calculator.tk.Label"), patch("calculator.tk.Button") as button, patch(
            "calculator.tk.StringVar"
        ) as display:
            window = CalculatorWindow(MagicMock())
            buttons = {call.kwargs["text"]: call.kwargs["command"] for call in button.call_args_list}
            for operation, expected in (("sin", "0"), ("cos", "1"), ("tan", "0")):
                with self.subTest(operation=operation):
                    window.calculator.clear()
                    buttons[operation]()
                    self.assertEqual(window.calculator.display, expected)
                    display.return_value.set.assert_called_with(expected)


if __name__ == "__main__":
    unittest.main()
