import re

from corrector.confusion_map import OCR_CONFUSIONS


class CandidateGenerator:

    def generate(self, equations):

        candidates = []

        # Original OCR output
        candidates.append(equations)

        # Generate one corrected version for each confusion
        for original, replacements in OCR_CONFUSIONS.items():

            for replacement in replacements:

                new_equations = []

                changed = False

                for equation in equations:

                    pattern = re.escape(original)

                    new_equation = re.sub(
                        pattern,
                        replacement,
                        equation
                    )

                    if new_equation != equation:
                        changed = True

                    new_equations.append(new_equation)

                if changed:
                    candidates.append(new_equations)

        return candidates