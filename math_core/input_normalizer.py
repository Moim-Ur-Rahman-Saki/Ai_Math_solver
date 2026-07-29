import re


class InputNormalizer:

    FUNCTIONS = (
        "sin",
        "cos",
        "tan",
        "log",
        "ln",
        "exp",
        "sqrt",
    )

    def normalize(self, expression: str) -> str:

        expression = expression.strip()

        # ------------------------
        # Unicode
        # ------------------------

        expression = expression.replace("−", "-")
        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")

        expression = expression.replace("π", "pi")

        expression = expression.replace("^", "**")

        # ------------------------
        # Square Root
        # ------------------------

        expression = re.sub(
            r"√\s*([a-zA-Z0-9()]+)",
            r"sqrt(\1)",
            expression,
        )

        # ------------------------
        # ln -> log
        # ------------------------

        expression = re.sub(
            r"\bln\s*\(",
            "log(",
            expression,
        )

        # ------------------------
        # e^(...)
        # ------------------------

        expression = re.sub(
            r"e\^\((.+)\)",
            r"exp(\1)",
            expression,
        )

        # ------------------------
        # d/dx(...)
        # ------------------------

        expression = re.sub(
            r"d\s*/\s*d([a-zA-Z])\((.+)\)",
            r"diff(\2,\1)",
            expression,
        )

        # ------------------------
        # ∫ ... dx
        # ------------------------

        integral = re.fullmatch(
            r"∫\s*(.+)\s*d([a-zA-Z])",
            expression,
        )

        if integral:

            body = integral.group(1).strip()

            variable = integral.group(2)

            expression = f"integrate({body},{variable})"

        # ------------------------
        # 2xcos(x) -> 2x*cos(x)
        # xsin(x)  -> x*sin(x)
        # ------------------------

        for func in self.FUNCTIONS:

            expression = re.sub(
                rf"(?<=[0-9a-zA-Z)]){func}\(",
                f"*{func}(",
                expression,
            )

        return expression