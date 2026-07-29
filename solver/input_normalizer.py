import re


class InputNormalizer:

    def normalize(self, text: str):

        text = text.strip()

        # Unicode powers
        superscripts = {
            "⁰": "^0",
            "¹": "^1",
            "²": "^2",
            "³": "^3",
            "⁴": "^4",
            "⁵": "^5",
            "⁶": "^6",
            "⁷": "^7",
            "⁸": "^8",
            "⁹": "^9",
        }

        for s, r in superscripts.items():
            text = text.replace(s, r)

        # Unicode operators
        text = text.replace("−", "-")
        text = text.replace("×", "*")
        text = text.replace("÷", "/")

        # Normalize spaces
        text = re.sub(r"\s+", " ", text)

        return text