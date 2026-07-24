from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class CubicSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        return StepSolution(
            steps=[
                "Recognize a cubic equation.",
                "Normalize the polynomial.",
                "Find all roots.",
                "Verify each root."
            ]
        )