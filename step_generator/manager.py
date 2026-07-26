from step_generator.linear_steps import LinearSteps
from step_generator.quadratic_steps import QuadraticSteps
from step_generator.cubic_steps import CubicSteps
from step_generator.integration_steps import IntegrationSteps
from step_generator.differentiation_steps import DifferentiationSteps
from step_generator.matrix_steps import MatrixSteps
from step_generator.trigonometry_steps import TrigonometrySteps
from step_generator.logarithm_steps import LogarithmSteps
from step_generator.exponential_steps import ExponentialSteps
from step_generator.system_steps import SystemSteps


GENERATORS = {
    "linear_equation": LinearSteps,
    "quadratic": QuadraticSteps,
    "cubic": CubicSteps,
    "integration": IntegrationSteps,
    "differentiation": DifferentiationSteps,
    "matrix": MatrixSteps,
    "trigonometry": TrigonometrySteps,
    "logarithm": LogarithmSteps,
    "exponential": ExponentialSteps,
    "linear_system": SystemSteps,
}


class EmptySteps:

    def generate(self, parsed, solution):
        from step_generator.models import StepSolution
        return StepSolution()


def generate_steps(parsed, concept, solution):

    print("Concept:", concept.name)

    generator = GENERATORS.get(
        concept.name,
        EmptySteps,
    )()

    return generator.generate(
        parsed,
        solution,
    )