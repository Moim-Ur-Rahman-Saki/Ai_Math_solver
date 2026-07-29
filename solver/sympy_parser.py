import re

from sympy import Eq, Derivative, Integral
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

    def normalize_equation(self, equation: str):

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

        equation = equation.replace("−", "-")
        equation = equation.replace("×", "*")
        equation = equation.replace("÷", "/")

        equation = equation.replace("^", "**")

        return equation

    def parse_equation(self, equation):

        equation = self.normalize_equation(equation)

        # ------------------------
        # Derivative
        # ------------------------

        match = re.fullmatch(
            r"(?:diff|Derivative)\s*\((.+),\s*([a-zA-Z])\s*\)",
            equation,
            flags=re.IGNORECASE,
        )

        if match:

            expr = parse_expr(
                match.group(1),
                transformations=self.transformations,
                evaluate=False,
            )

            variable = parse_expr(
                match.group(2),
                evaluate=False,
            )

            return Derivative(
                expr,
                variable,
                evaluate=False,
            )

        # ------------------------
        # Integration
        # ------------------------

        match = re.fullmatch(
            r"(?:integrate|Integral)\s*\((.+),\s*([a-zA-Z])\s*\)",
            equation,
            flags=re.IGNORECASE,
        )

        if match:

            expr = parse_expr(
                match.group(1),
                transformations=self.transformations,
                evaluate=False,
            )

            variable = parse_expr(
                match.group(2),
                evaluate=False,
            )

            return Integral(
                expr,
                variable,
                
            )

        # ------------------------
        # Equation
        # ------------------------

        if "=" in equation:

            left, right = equation.split("=", 1)

            left_expr = parse_expr(
                left,
                transformations=self.transformations,
                evaluate=False,
            )

            right_expr = parse_expr(
                right,
                transformations=self.transformations,
                evaluate=False,
            )

            return Eq(
                left_expr,
                right_expr,
            )

        # ------------------------
        # Normal Expression
        # ------------------------

        expr = parse_expr(
            equation,
            transformations=self.transformations,
            evaluate=False,
        )

        return expr

    def parse(self, equations):

        parsed = []

        for equation in equations:

            parsed.append(
                self.parse_equation(
                    equation,
                )
            )

        return parsed