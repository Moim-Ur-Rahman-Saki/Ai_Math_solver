from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class IntegrationSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        steps = []

        steps.append(
            "Integrate the given expression."
        )

        steps.append(
            "Identify the appropriate integration rule."
        )

        steps.append(
            "Apply the rule and simplify the result."
        )

        if solution["success"]:

            result = solution["solution"][0]

            steps.append(
                f"Integral = {result} + C"
            )

        else:

            steps.append(
                "Unable to integrate."
            )

        return StepSolution(
            steps=steps,
        )