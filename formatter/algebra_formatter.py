from formatter.response import FormattedResponse


class AlgebraFormatter:

    def format(
        self,
        parsed,
        solution,
        step_solution,
    ):

        problem = str(parsed[0])

        if solution.get("success", False):

            answers = []

            for item in solution.get("solution", []):

                # Dictionary output
                if isinstance(item, dict):

                    for variable, value in item.items():
                        answers.append(f"{variable} = {value}")

                # Plain value output (future support)
                else:
                    answers.append(str(item))

            if answers:
                answer = "\n".join(answers)
            else:
                answer = "No solution."

        else:

            answer = "No solution found."

        return FormattedResponse(
            problem=problem,
            steps=step_solution.steps,
            answer=answer,
        )