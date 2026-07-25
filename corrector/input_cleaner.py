import re


class InputCleaner:

    COMMANDS = [

        "solve",
        "find",
        "calculate",
        "evaluate",
        "compute",
        "determine",

    ]

    def clean(
        self,
        text: str,
    ):

        cleaned = text.strip()

        cleaned = cleaned.lower()

        for command in self.COMMANDS:

            cleaned = re.sub(

                rf"^{command}\s+",

                "",

                cleaned,

            )

        return cleaned