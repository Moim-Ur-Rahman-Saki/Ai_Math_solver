from sympy import Eq, sin, cos, tan

from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class TrigonometrySteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        equation = parsed[0]

        if not isinstance(equation, Eq):
            return StepSolution()

        lhs = equation.lhs
        rhs = equation.rhs

        steps = []

        steps.append(
            f"Original equation: {lhs} = {rhs}"
        )

        # ----------------------------
        # Detect Function
        # ----------------------------

        if lhs.func == sin:

            steps.append("Identify the trigonometric function:")
            steps.append("Sine")

            steps.append("Use the standard sine values.")

        elif lhs.func == cos:

            steps.append("Identify the trigonometric function:")
            steps.append("Cosine")

            steps.append("Use the standard cosine values.")

        elif lhs.func == tan:

            steps.append("Identify the trigonometric function:")
            steps.append("Tangent")

            steps.append("Use the standard tangent values.")

        else:

            steps.append("Identify the trigonometric function.")

        # ----------------------------
        # Solution
        # ----------------------------

        if solution["success"]:

            steps.append("Solve the equation:")

            for item in solution["solution"]:

                if isinstance(item, dict):

                    for variable, value in item.items():
                        steps.append(f"{variable} = {value}")

                else:

                    steps.append(str(item))

            steps.append("Verification:")
            steps.append(
                "Substitute the solution into the original equation."
            )

        else:

            steps.append("No solution found.")

        return StepSolution(
            steps=steps,
        )