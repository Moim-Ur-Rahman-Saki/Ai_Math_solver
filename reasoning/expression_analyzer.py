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

    def extract_concepts(
        self,
        expr,
        raw_text="",
    ):

        concepts = []

        text = raw_text.lower()

        # ==========================================
        # Raw Input Detection (Highest Priority)
        # ==========================================

        if any(word in text for word in [
            "integrate",
            "integral",
            "∫",
        ]):
            concepts.append("integration")

        if any(word in text for word in [
            "differentiate",
            "derivative",
            "diff",
        ]):
            concepts.append("differentiation")

        if any(word in text for word in [
            "log",
            "ln",
        ]):
            concepts.append("logarithm")

        if any(word in text for word in [
            "exp",
            "exponential",
        ]):
            concepts.append("exponential")

        # ==========================================
        # Expression Detection
        # ==========================================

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