from output.printer import (
    title,
    heading,
    final_heading,
    success,
    blank,
)
from output.math_formatter import format_math


class OutputManager:

    def show_problem(self, problem):

        title("AI Math Tutor")

        heading("Problem")

        print(format_math(problem))

    def show_concept(self, concept):

        if not concept:
            return

        heading("Concept")

        print(
            concept.replace(
                "_",
                " ",
            ).title()
        )

    def show_difficulty(self, difficulty):

        if not difficulty:
            return

        heading("Difficulty")

        print(difficulty)

    def show_solution(self, steps):

        heading("Solution")

        for index, step in enumerate(steps, start=1):

            print(f"Step {index}")

            print(
                format_math(step)
            )

            blank()

     

    def show_verification(self, verification):

        if not verification:
            return

        heading("Verification")

        success(verification)

    def show_answer(self, answer):

        if not answer:
            return

        final_heading()

        print(
            format_math(answer)
        )

        blank()