from llm.prompts import (
    teacher,
    exam,
    hint,
    quiz,
)


class PromptBuilder:

    def build(
        self,
        mode,
        question,
        concept,
        difficulty,
        plan,
    ):

        if mode == "teacher":

            return teacher.build(
                question,
                concept,
                difficulty,
                plan,
            )

        elif mode == "exam":

            return exam.build(
                question,
                concept,
                difficulty,
                plan,
            )

        elif mode == "hint":

            return hint.build(
                question,
                concept,
                difficulty,
                plan,
            )

        elif mode == "quiz":

            return quiz.build(
                question,
                concept,
                difficulty,
                plan,
            )

        raise ValueError(
            f"Unknown mode: {mode}"
        )