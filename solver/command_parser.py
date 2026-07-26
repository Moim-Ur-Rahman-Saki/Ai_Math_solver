import re

from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
)


class CommandParser:

    def __init__(self):

        self.transformations = (
            standard_transformations
            + (implicit_multiplication_application,)
        )

    def parse(self, text: str):

        text = text.strip()

        # -------------------------
        # diff(expr, var)
        # -------------------------

        match = re.fullmatch(

            r"diff\s*\((.*)\s*,\s*([A-Za-z]\w*)\s*\)",

            text,

        )

        if match:

            expr = parse_expr(

                match.group(1),

                transformations=self.transformations,

            )

            variable = parse_expr(

                match.group(2),

            )

            return {

                "command": "diff",

                "expression": expr,

                "variable": variable,

            }

        # -------------------------
        # integrate(expr, var)
        # -------------------------

        match = re.fullmatch(

            r"integrate\s*\((.*)\s*,\s*([A-Za-z]\w*)\s*\)",

            text,

        )

        if match:

            expr = parse_expr(

                match.group(1),

                transformations=self.transformations,

            )

            variable = parse_expr(

                match.group(2),

            )

            return {

                "command": "integrate",

                "expression": expr,

                "variable": variable,

            }

        return None