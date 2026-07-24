from sympy import Eq, solve

from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution


class LinearSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        equation = parsed[0]

        if not isinstance(equation, Eq):
            return StepSolution()

        steps = []

        lhs = equation.lhs
        rhs = equation.rhs

        steps.append(f"Original equation: {lhs} = {rhs}")

        variable = list(equation.free_symbols)[0]

        # constant term
        constant = lhs.subs(variable, 0)

        if constant != 0:

            lhs = lhs - constant
            rhs = rhs - constant

            steps.append(
                f"Subtract {constant} from both sides:"
            )
            steps.append(f"{lhs} = {rhs}")

        # coefficient
        coefficient = lhs.coeff(variable)

        if coefficient != 1:

            lhs = lhs / coefficient
            rhs = rhs / coefficient

            steps.append(
                f"Divide both sides by {coefficient}:"
            )
            steps.append(f"{lhs} = {rhs}")

        if solution["success"]:

            answer = solution["solution"][0]

            value = answer[variable]

            steps.append("Final answer:")
            steps.append(f"{variable} = {value}")

            steps.append("Verification:")
            steps.append(
                f"Substitute {variable}={value} into the original equation."
            )

        else:

            steps.append("No solution found.")

        return StepSolution(steps=steps)