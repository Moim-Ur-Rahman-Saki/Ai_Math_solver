from sympy import Derivative, Pow

from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class DifferentiationSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        expression = parsed[0]

        if not isinstance(expression, Derivative):
            return StepSolution()

        steps = []

        variable = expression.variables[0]
        function = expression.expr

        steps.append(
            f"Original expression: d/d{variable}({function})"
        )

        # Power Rule
        if isinstance(function, Pow):

            base = function.base
            exponent = function.exp

            steps.append("Identify the rule:")
            steps.append("Power Rule")

            steps.append(f"Exponent n = {exponent}")

            steps.append(
                "Apply the rule: d/dx(x^n) = n*x^(n-1)"
            )

        else:

            steps.append("Apply the differentiation rule.")

        if solution["success"]:

            result = solution["solution"][0]

            steps.append("Simplify the result:")
            steps.append(str(result))

        else:

            steps.append("Unable to differentiate.")

        return StepSolution(
            steps=steps,
        )