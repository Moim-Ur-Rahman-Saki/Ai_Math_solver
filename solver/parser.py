from sympy import (
    Eq,
    Derivative,
    Integral,
)

from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
)

import re


class MathParser:

    def __init__(self):

        self.transformations = (
            standard_transformations
            + (
                implicit_multiplication_application,
            )
        )

    def parse_expression(self, expression):

        return parse_expr(
            expression,
            transformations=self.transformations,
        )

    def parse_equation(self, equation):

        left, right = equation.split("=")

        return Eq(
            self.parse_expression(left),
            self.parse_expression(right),
        )

    def parse_derivative(self, text):

        # diff(expr, x)

        match = re.fullmatch(
            r"diff\((.*),\s*([a-zA-Z]+)\)",
            text,
        )

        if match:

            expr = self.parse_expression(
                match.group(1)
            )

            var = self.parse_expression(
                match.group(2)
            )

            return Derivative(
                expr,
                var,
            )

        # d/dx(expr)

        match = re.fullmatch(
            r"d/d([a-zA-Z]+)\((.*)\)",
            text,
        )

        if match:

            var = self.parse_expression(
                match.group(1)
            )

            expr = self.parse_expression(
                match.group(2)
            )

            return Derivative(
                expr,
                var,
            )

        return None

    def parse_integral(self, text):

        match = re.fullmatch(
            r"integrate\((.*),\s*([a-zA-Z]+)\)",
            text,
        )

        if match:

            expr = self.parse_expression(
                match.group(1)
            )

            var = self.parse_expression(
                match.group(2)
            )

            return Integral(
                expr,
                var,
            )

        return None