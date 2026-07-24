from formatter.response import FormattedResponse


class MatrixFormatter:

    def format(
        self,
        parsed,
        solution,
        step_solution,
    ):

        return FormattedResponse(
            problem=str(parsed[0]),
            steps=step_solution.steps,
            answer=str(solution["solution"]),
        )