from sympy import Eq, exp

from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class ExponentialSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        equation = parsed[0]

        if not isinstance(equation, Eq):
            return StepSolution()

        lhs = equation.lhs
        rhs = equation.rhs

        steps = []

        # Original equation
        steps.append(
            f"Original equation: {lhs} = {rhs}"
        )

        # Detect exponential
        if lhs.func == exp:

            steps.append("Identify the function:")
            steps.append("Exponential")

            steps.append(
                "Apply the natural logarithm to both sides:"
            )

            steps.append(
                f"log({lhs}) = log({rhs})"
            )

            steps.append(
                f"Simplify: x = log({rhs})"
            )

        else:

            steps.append("Apply the exponential rule.")

        # Solution
        if solution["success"]:

            steps.append("Verification:")

            for item in solution["solution"]:

                if isinstance(item, dict):

                    for variable, value in item.items():
                        steps.append(
                            f"{variable} = {value}"
                        )

                else:

                    steps.append(str(item))

            steps.append(
                "Substitute the answer into the original equation."
            )

        else:

            steps.append("No solution found.")

        return StepSolution(
            steps=steps,
        )