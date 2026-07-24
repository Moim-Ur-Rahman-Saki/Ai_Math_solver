from sympy import Integral, Pow

from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class IntegrationSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        expression = parsed[0]

        if not isinstance(expression, Integral):
            return StepSolution()

        steps = []

        variable = expression.variables[0]
        function = expression.function

        steps.append(
            f"Original expression: ∫ {function} d{variable}"
        )

        # Power Rule
        if isinstance(function, Pow):

            base = function.base
            exponent = function.exp
            new_exponent = exponent + 1

            steps.append("Identify the rule:")
            steps.append("Power Rule")

            steps.append(f"Exponent n = {exponent}")
            steps.append(f"Increase the exponent: n + 1 = {new_exponent}")

            steps.append(
                "Apply the rule: ∫x^n dx = x^(n+1)/(n+1)"
            )

        else:

            steps.append("Apply the integration rule.")

        if solution["success"]:

            result = solution["solution"][0]

            steps.append("Simplify the result:")
            steps.append(f"{result} + C")

        else:

            steps.append("Unable to integrate.")

        return StepSolution(
            steps=steps,
        )