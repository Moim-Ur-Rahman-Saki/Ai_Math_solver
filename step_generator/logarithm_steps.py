from sympy import Eq, log

from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class LogarithmSteps(BaseStepGenerator):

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

        if lhs.func == log:

            steps.append("Identify the function:")
            steps.append("Natural logarithm")

            steps.append("Convert to exponential form:")

            exponent = rhs

            steps.append(
                f"x = exp({exponent})"
            )

        if solution["success"]:

            steps.append("Simplify:")

            for item in solution["solution"]:

                if isinstance(item, dict):

                    for variable, value in item.items():
                        steps.append(
                            f"{variable} = {value}"
                        )

                else:

                    steps.append(str(item))

            steps.append("Verification:")
            steps.append(
                "Substitute the value into log(x)."
            )

        else:

            steps.append("No solution found.")

        return StepSolution(
            steps=steps,
        )