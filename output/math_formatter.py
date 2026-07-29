import re


SUPERSCRIPT = {
    "0": "⁰",
    "1": "¹",
    "2": "²",
    "3": "³",
    "4": "⁴",
    "5": "⁵",
    "6": "⁶",
    "7": "⁷",
    "8": "⁸",
    "9": "⁹",
    "-": "⁻",
}


def superscript(number):

    return "".join(
        SUPERSCRIPT.get(ch, ch)
        for ch in str(number)
    )


def format_math(expression):

    text = str(expression)

    # ----------------------------------
    # Constants
    # ----------------------------------

    text = text.replace("pi", "π")
    text = text.replace("oo", "∞")

    # ----------------------------------
    # exp(x) -> e^(x)
    # ----------------------------------

    text = re.sub(
        r"exp\((.*?)\)",
        r"e^(\1)",
        text,
    )

    # ----------------------------------
    # log(x) -> ln(x)
    # ----------------------------------

    text = text.replace(
        "log(",
        "ln(",
    )

    # ----------------------------------
    # sqrt(x)
    # ----------------------------------

    text = re.sub(
        r"sqrt\((.*?)\)",
        r"√(\1)",
        text,
    )

    # ----------------------------------
    # x**2 -> x²
    # ----------------------------------

    def power(match):

        base = match.group(1)

        exponent = superscript(
            match.group(2)
        )

        return f"{base}{exponent}"

    text = re.sub(
        r"([A-Za-z0-9\)\]])\*\*(-?\d+)",
        power,
        text,
    )

    # ----------------------------------
    # Remove multiplication
    # ----------------------------------

    text = re.sub(
        r"(\d+)\*([A-Za-z\(])",
        r"\1\2",
        text,
    )

    text = re.sub(
        r"([A-Za-z\)])\*([A-Za-z\(])",
        r"\1\2",
        text,
    )

    text = re.sub(
        r"\)\*\(",
        ")(",
        text,
    )

    # ----------------------------------
    # + -  -> -
    # ----------------------------------

    text = text.replace("+ -", "- ")

    # ----------------------------------
    # 1*x -> x
    # ----------------------------------

    text = re.sub(
        r"\b1([A-Za-z])",
        r"\1",
        text,
    )

    # ----------------------------------
    # Spaces
    # ----------------------------------

    text = text.replace(",", ", ")

    text = re.sub(
        r"\s+",
        " ",
        text,
    )

    return text.strip()