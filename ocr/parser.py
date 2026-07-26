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

            # ----------------------------
            # Function-style expressions
            # ----------------------------
            if (
                line.startswith("integrate(")
                or line.startswith("diff(")
                or line.startswith("limit(")
                or line.startswith("Matrix(")
                or line.startswith("det(")
                or line.startswith("simplify(")
                or line.startswith("expand(")
                or line.startswith("factor(")
                or line.startswith("solve(")
            ):

                equations.append(line)

            # ----------------------------
            # Normal equations
            # ----------------------------
            elif "=" in line:

                equations.append(line)

            # ----------------------------
            # Question on one line,
            # answer on next line
            # ----------------------------
            elif (
                i + 1 < len(lines)
                and re.fullmatch(r"\d+", lines[i + 1])
            ):

                equations.append(
                    f"{line} = {lines[i + 1]}"
                )

                i += 1

            # ----------------------------
            # Plain mathematical expression
            # ----------------------------
            elif re.search(r"[a-zA-Z0-9+\-*/^()]", line):

                equations.append(line)

            i += 1

        return equations