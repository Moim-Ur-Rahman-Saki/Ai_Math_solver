from sympy import Eq, Poly

from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class QuadraticSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        equation = parsed[0]

        if not isinstance(equation, Eq):
            return StepSolution()

        expression = equation.lhs - equation.rhs

        variable = list(expression.free_symbols)[0]

        poly = Poly(expression, variable)

        a, b, c = poly.all_coeffs()

        steps = []

        # Original equation
        steps.append(
            f"Original equation: {equation.lhs} = {equation.rhs}"
        )

        # Coefficients
        steps.append("Identify coefficients:")
        steps.append(f"a = {a}")
        steps.append(f"b = {b}")
        steps.append(f"c = {c}")

        # Discriminant
        delta = b**2 - 4*a*c

        steps.append("Compute the discriminant:")
        steps.append(f"Δ = b² - 4ac")
        steps.append(f"Δ = ({b})² - 4×({a})×({c})")
        steps.append(f"Δ = {delta}")

        # Formula
        steps.append("Apply the quadratic formula:")
        steps.append(
            f"x = (-({b}) ± √({delta})) / (2×{a})"
        )

        # Roots
        if solution["success"]:

            steps.append("Compute the roots:")

            for item in solution["solution"]:

                value = item[variable]
                steps.append(f"{variable} = {value}")

            steps.append("Verification:")
            steps.append(
                "Substitute each root into the original equation."
            )

        else:

            steps.append("No real solution found.")

        return StepSolution(
            steps=steps,
        )