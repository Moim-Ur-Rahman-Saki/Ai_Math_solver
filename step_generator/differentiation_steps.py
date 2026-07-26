from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class DifferentiationSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        steps = []

        steps.append(
            "Differentiate the given expression."
        )

        steps.append(
            "Identify the appropriate differentiation rule."
        )

        steps.append(
            "Apply the rule and simplify the result."
        )

        if solution["success"]:

            result = solution["solution"][0]

            steps.append(
                f"Derivative = {result}"
            )

        else:

            steps.append(
                "Unable to differentiate."
            )

        return StepSolution(
            steps=steps,
        )