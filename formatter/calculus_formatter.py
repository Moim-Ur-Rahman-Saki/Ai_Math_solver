from sympy import Integral

from formatter.response import FormattedResponse


class CalculusFormatter:

    def format(
        self,
        parsed,
        solution,
        step_solution,
    ):

        expression = parsed[0]

        answer = ""

        if solution["success"]:

            answer = str(solution["solution"][0])

            if isinstance(expression, Integral):
                answer += " + C"

        else:
            answer = "No solution found."

        return FormattedResponse(
            problem=str(expression),
            steps=step_solution.steps,
            answer=answer,
        )