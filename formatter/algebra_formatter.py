from formatter.response import FormattedResponse

from output.math_formatter import format_math


class AlgebraFormatter:

    def format(
        self,
        parsed,
        solution,
        step_solution,
    ):

        problem = format_math(
            parsed[0],
        )

        # ---------------------------------
        # Failed
        # ---------------------------------

        if not solution.get("success", False):

            return FormattedResponse(
                problem=problem,
                steps=step_solution.steps,
                answer="No solution found.",
            )

        # ---------------------------------
        # Pure Expression
        # ---------------------------------

        if solution.get("solver") == "expression":

            answer = format_math(
                solution["solution"][0],
            )

            return FormattedResponse(
                problem=problem,
                steps=step_solution.steps,
                answer=answer,
            )

        # ---------------------------------
        # Equation Solution
        # ---------------------------------

        answers = []

        for item in solution.get("solution", []):

            if isinstance(item, dict):

                for variable, value in item.items():

                    answers.append(

                        f"{format_math(variable)} = {format_math(value)}"

                    )

            else:

                answers.append(
                    format_math(item)
                )

        answer = "\n".join(
            answers,
        )

        return FormattedResponse(
            problem=problem,
            steps=step_solution.steps,
            answer=answer,
        )