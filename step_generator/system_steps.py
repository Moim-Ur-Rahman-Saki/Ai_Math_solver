from step_generator.models import StepSolution


class SystemSteps:

    def generate(
        self,
        parsed,
        solution,
    ):

        steps = []

        # -------------------------
        # Original System
        # -------------------------

        steps.append(
            "Original system:"
        )

        for equation in parsed:

            steps.append(
                str(equation)
            )

        # -------------------------
        # Solve
        # -------------------------

        steps.append(
            "Solve the system of equations."
        )

        # -------------------------
        # Final Solution
        # -------------------------

        if solution["solution"]:

            answer = solution["solution"][0]

            for variable, value in answer.items():

                steps.append(
                    f"{variable} = {value}"
                )

        return StepSolution(
            steps=steps,
        )