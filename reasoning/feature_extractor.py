from sympy import (
    Eq,
    Pow,
    Rational,
    Integer,
    Integral,
    Derivative,
    MatrixBase,
    log,
    exp,
    sin,
    cos,
    tan,
)

from reasoning.models import MathMetadata, MathFeatures


class FeatureExtractor:

    def extract(self, metadata: MathMetadata):

        features = MathFeatures()

        max_degree = 0

        for expression in metadata.expressions:

            # Equation হলে দুই পাশ analyze করো
            if isinstance(expression, Eq):
                expressions = [
                    expression.lhs,
                    expression.rhs,
                ]
            else:
                # Integral, Derivative, Matrix, Expression
                expressions = [
                    expression,
                ]

            for expr in expressions:

                # Degree
                try:
                    poly = expr.as_poly()

                    if poly:
                        max_degree = max(
                            max_degree,
                            poly.total_degree(),
                        )

                except Exception:
                    pass

                # Power
                if expr.has(Pow):
                    features.has_power = True

                # Fraction
                for number in expr.atoms(Rational):

                    if not isinstance(number, Integer):
                        features.has_fraction = True
                        break

                # Trigonometry
                if expr.has(sin, cos, tan):
                    features.has_trigonometry = True

                # Logarithm
                if expr.has(log):
                    features.has_logarithm = True

                # Exponential
                if expr.has(exp):
                    features.has_exponential = True

                # Integral
                if expr.has(Integral):
                    features.has_integral = True

                # Derivative
                if expr.has(Derivative):
                    features.has_derivative = True

                # Matrix
                if isinstance(expr, MatrixBase):
                    features.has_matrix = True

        features.degree = max_degree

        return features