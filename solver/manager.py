from corrector.manager import auto_correct

from solver.sympy_parser import SympyParser

from solver.linear_solver import LinearSolver
from solver.quadratic_solver import QuadraticSolver
from solver.cubic_solver import CubicSolver
from solver.polynomial_solver import PolynomialSolver
from solver.system_solver import SystemSolver
from solver.trigonometry_solver import TrigonometrySolver
from solver.logarithm_solver import LogarithmSolver
from solver.exponential_solver import ExponentialSolver
from solver.matrix_solver import MatrixSolver
from solver.integration_solver import IntegrationSolver
from solver.differentiation_solver import DifferentiationSolver
from solver.sympy_solver import SympySolver


parser = SympyParser()


SOLVERS = {
    "linear_equation": LinearSolver,
    "quadratic": QuadraticSolver,
    "cubic": CubicSolver,
    "polynomial": PolynomialSolver,
    "linear_system": SystemSolver,
    "trigonometry": TrigonometrySolver,
    "logarithm": LogarithmSolver,
    "exponential": ExponentialSolver,
    "matrix": MatrixSolver,
    "integration": IntegrationSolver,
    "differentiation": DifferentiationSolver,
}


def parse_equations(equations):
    """
    Correct OCR/text and parse into SymPy expressions.
    """

    equations = auto_correct(equations)

    return parser.parse(equations)


def get_solver(concept):
    """
    Return the appropriate solver
    based on detected concept.
    """

    solver_class = SOLVERS.get(
        concept.name,
        SympySolver,
    )

    return solver_class()


def solve_equations(parsed, concept):
    """
    Solve using the selected solver.
    """

    solver = get_solver(concept)

    return solver.solve(parsed)