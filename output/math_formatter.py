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


def format_math(text):

    text = str(text)

    # ----------------------------------
    # Constants
    # ----------------------------------

    text = text.replace("pi", "π")
    text = text.replace("oo", "∞")

    # ----------------------------------
    # sqrt(x) -> √(x)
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
    # 2*x -> 2x
    # ----------------------------------

    text = re.sub(

        r"(\d+)\*([A-Za-z])",

        r"\1\2",

        text,

    )

    # ----------------------------------
    # x*y -> xy
    # ----------------------------------

    text = re.sub(

        r"([A-Za-z])\*([A-Za-z])",

        r"\1\2",

        text,

    )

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

    return text