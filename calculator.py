"""A small desktop calculator."""

import math
import tkinter as tk
from decimal import Decimal, DecimalException, localcontext


class Calculator:
    def __init__(self):
        self.clear()

    def clear(self):
        self.display = "0"
        self.left = None
        self.operator = None
        self.new_entry = True

    def digit(self, digit):
        if self.display == "Error" or self.new_entry:
            self.display = digit
            self.new_entry = False
        elif self.display == "0":
            self.display = digit
        else:
            self.display += digit

    def decimal_point(self):
        if self.display == "Error" or self.new_entry:
            self.display = "0."
            self.new_entry = False
        elif "." not in self.display:
            self.display += "."

    def sign(self):
        if self.display not in ("0", "Error"):
            self.display = (
                self.display[1:] if self.display.startswith("-") else "-" + self.display
            )

    def choose_operator(self, operator):
        if self.display == "Error":
            return
        if self.operator and not self.new_entry:
            self.equals()
            if self.display == "Error":
                return
        self.left = Decimal(self.display)
        self.operator = operator
        self.new_entry = True

    def equals(self):
        if not self.operator or self.new_entry or self.display == "Error":
            return
        try:
            right = Decimal(self.display)
            with localcontext() as context:
                context.prec = 12
                if self.operator == "+":
                    result = self.left + right
                elif self.operator == "−":
                    result = self.left - right
                elif self.operator == "×":
                    result = self.left * right
                else:
                    result = self.left / right
                result = result.normalize()
                self.display = (
                    format(result, "f") if -6 <= result.adjusted() < 12 else str(result)
                )
        except DecimalException:
            self.display = "Error"
        self.left = None
        self.operator = None
        self.new_entry = True

    def trigonometry(self, operation):
        if self.display == "Error":
            return
        try:
            angle = math.remainder(float(Decimal(self.display)), 360)
            if operation == "tan" and abs(angle) == 90:
                raise ValueError
            if angle in (-180, -90, 0, 90, 180):
                values = {
                    "sin": {-180: 0, -90: -1, 0: 0, 90: 1, 180: 0},
                    "cos": {-180: -1, -90: 0, 0: 1, 90: 0, 180: -1},
                    "tan": {-180: 0, 0: 0, 180: 0},
                }
                result = Decimal(values[operation][angle])
            else:
                result = Decimal(str(getattr(math, operation)(math.radians(angle))))
            with localcontext() as context:
                context.prec = 12
                result = result.normalize()
                self.display = (
                    format(result, "f") if -6 <= result.adjusted() < 12 else str(result)
                )
            self.new_entry = not bool(self.operator)
        except (DecimalException, ValueError, OverflowError):
            self.display = "Error"
            self.left = None
            self.operator = None
            self.new_entry = True


class CalculatorWindow:
    def __init__(self, root):
        self.calculator = Calculator()
        root.title("Calculator")
        root.resizable(False, False)
        self.display = tk.StringVar(value="0")
        tk.Label(root, textvariable=self.display, anchor="e", width=20, font=("Arial", 24)).grid(
            row=0, column=0, columnspan=4, sticky="ew", padx=8, pady=8
        )
        buttons = (
            ("sin", "cos", "tan", ""),
            ("C", "±", "÷", "×"),
            ("7", "8", "9", "−"),
            ("4", "5", "6", "+"),
            ("1", "2", "3", "="),
            ("0", ".", "", ""),
        )
        for row, labels in enumerate(buttons, start=1):
            for column, label in enumerate(labels):
                if label:
                    tk.Button(
                        root,
                        text=label,
                        width=5,
                        height=2,
                        font=("Arial", 18),
                        command=lambda value=label: self.press(value),
                    ).grid(row=row, column=column, sticky="nsew", padx=2, pady=2)
        root.bind("<Key>", self.keypress)

    def press(self, value):
        if value in "0123456789":
            self.calculator.digit(value)
        elif value == ".":
            self.calculator.decimal_point()
        elif value == "C":
            self.calculator.clear()
        elif value == "±":
            self.calculator.sign()
        elif value == "=":
            self.calculator.equals()
        elif value in ("sin", "cos", "tan"):
            self.calculator.trigonometry(value)
        else:
            self.calculator.choose_operator(value)
        self.display.set(self.calculator.display)

    def keypress(self, event):
        keys = {"*": "×", "/": "÷", "-": "−", "\r": "=", "\n": "="}
        value = keys.get(event.char, event.char)
        if value in "0123456789.+=" or value in ("×", "÷", "−"):
            if value:
                self.press(value)
        elif event.keysym == "Escape":
            self.press("C")


if __name__ == "__main__":
    window = tk.Tk()
    CalculatorWindow(window)
    window.mainloop()
