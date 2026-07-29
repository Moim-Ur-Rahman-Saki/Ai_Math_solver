import re


class MathDetectors:

    @staticmethod
    def is_derivative(text: str):

        text = text.strip()

        return (

            text.startswith("diff(")

            or re.match(
                r"^d\s*/\s*d[a-zA-Z]+\s*\(",
                text,
            )

            is not None
        )

    @staticmethod
    def is_integral(text: str):

        text = text.strip()

        return (

            text.startswith("integrate(")

            or text.startswith("∫")

        )

    @staticmethod
    def is_equation(text: str):

        return "=" in text