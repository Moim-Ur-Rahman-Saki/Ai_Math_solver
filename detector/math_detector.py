import re


class MathDetector:

    def detect(self, equations):

        text = " ".join(equations).lower()

        # Calculus
        if "integral" in text or "∫" in text:
            return "calculus"

        if "d/dx" in text or "diff" in text:
            return "calculus"

        if "lim" in text:
            return "calculus"

        # Trigonometry
        if re.search(r"\b(sin|cos|tan|cot|sec|csc)\b", text):
            return "trigonometry"

        # Logarithm
        if re.search(r"\b(log|ln)\b", text):
            return "logarithm"

        # Matrix
        if "[" in text and "]" in text:
            return "matrix"

        # Quadratic
        if "^2" in text or "**2" in text:
            return "quadratic"

        # Linear Equation
        if "=" in text:
            return "linear"

        return "unknown"