from sympy import Eq
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
)


class SympyParser:

    def __init__(self):

        self.transformations = (
            standard_transformations
            + (implicit_multiplication_application,)
        )

    def normalize_equation(self, equation: str) -> str:
        """
        Normalize user input before parsing.
        """

        superscripts = {
            "⁰": "^0",
            "¹": "^1",
            "²": "^2",
            "³": "^3",
            "⁴": "^4",
            "⁵": "^5",
            "⁶": "^6",
            "⁷": "^7",
            "⁸": "^8",
            "⁹": "^9",
        }

        for symbol, replacement in superscripts.items():
            equation = equation.replace(symbol, replacement)

        # Unicode operators
        equation = equation.replace("−", "-")
        equation = equation.replace("×", "*")
        equation = equation.replace("÷", "/")

        # Python power operator
        equation = equation.replace("^", "**")

        return equation

    def parse_equation(self, equation):

        equation = self.normalize_equation(equation)

        if "=" in equation:

            left, right = equation.split("=")

            left_expr = parse_expr(
                left,
                transformations=self.transformations,
            )

            right_expr = parse_expr(
                right,
                transformations=self.transformations,
            )

            return Eq(left_expr, right_expr)

        return parse_expr(
            equation,
            transformations=self.transformations,
        )

    def parse(self, equations):

        parsed = []

        for equation in equations:
            parsed.append(
                self.parse_equation(equation)
            )

        return parsed