from sympy import (
    Eq,
    Integral,
    Derivative,
    MatrixBase,
)


class ExpressionTypeAnalyzer:

    def detect(self, expr):

        if isinstance(expr, Eq):
            return "equation"

        if isinstance(expr, Derivative):
            return "derivative"

        if isinstance(expr, Integral):
            return "integration"

        if isinstance(expr, MatrixBase):
            return "matrix"

        return "expression"