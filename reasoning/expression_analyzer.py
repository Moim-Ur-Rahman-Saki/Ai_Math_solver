from sympy import (
    Integral,
    Derivative,
    log,
    exp,
    sin,
    cos,
    tan,
    Pow,
)


class ExpressionAnalyzer:

    def extract_concepts(self, expr):

        concepts = []

        if expr.has(Integral):
            concepts.append("integration")

        if expr.has(Derivative):
            concepts.append("differentiation")

        if expr.has(log):
            concepts.append("logarithm")

        if expr.has(exp):
            concepts.append("exponential")

        if expr.has(sin, cos, tan):
            concepts.append("trigonometry")

        if expr.has(Pow):
            concepts.append("power")

        try:

            poly = expr.as_poly()

            if poly:

                concepts.append("polynomial")

        except Exception:
            pass

        return list(dict.fromkeys(concepts))