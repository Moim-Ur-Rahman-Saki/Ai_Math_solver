import re


class RuleDetector:

    def detect(self, equations):

        rules = []

        text = " ".join(equations).lower()

        # Linear
        if "=" in text:
            rules.append("linear")

        # Quadratic
        if re.search(r"\^2|²", text):
            rules.append("quadratic")

        # Trigonometry
        if any(x in text for x in ["sin", "cos", "tan"]):
            rules.append("trigonometry")

        # Derivative
        if "d/dx" in text:
            rules.append("derivative")

        # Integration
        if "∫" in text:
            rules.append("integration")

        return rules