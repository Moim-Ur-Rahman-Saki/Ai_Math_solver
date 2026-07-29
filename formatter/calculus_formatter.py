from sympy import Integral

from formatter.response import FormattedResponse

from output.math_formatter import format_math


class CalculusFormatter:

    def format(
        self,
        parsed,
        solution,
        step_solution,
    ):

        expression = parsed[0]

        problem = format_math(
            expression,
        )

        if not solution.get("success"):

            return FormattedResponse(
                problem=problem,
                steps=step_solution.steps,
                answer="No solution found.",
            )

        answer = format_math(
            solution["solution"][0],
        )

        if isinstance(
            expression,
            Integral,
        ):
            answer += " + C"

        return FormattedResponse(
            problem=problem,
            steps=step_solution.steps,
            answer=answer,
        )