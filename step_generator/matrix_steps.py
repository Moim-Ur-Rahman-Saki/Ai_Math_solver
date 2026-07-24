from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class MatrixSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        return StepSolution(
            steps=[
                "Recognize the matrix operation.",
                "Check matrix dimensions.",
                "Apply the required matrix algorithm.",
                "Verify the result."
            ]
        )