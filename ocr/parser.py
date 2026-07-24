import re


class MathParser:

    def parse(self, text: str):

        if not text:
            return []

        equations = []

        lines = [
            re.sub(r"\s+", " ", line.strip())
            for line in text.splitlines()
            if line.strip()
        ]

        i = 0

        while i < len(lines):

            line = lines[i]

            # যদি আগেই '=' থাকে
            if "=" in line:
                equations.append(line)

            # যদি equation আর answer আলাদা লাইনে থাকে
            elif (
                i + 1 < len(lines)
                and re.fullmatch(r"\d+", lines[i + 1])
            ):
                equations.append(f"{line} = {lines[i + 1]}")
                i += 1

            i += 1

        return equations