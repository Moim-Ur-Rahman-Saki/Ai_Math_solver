from solver.linear_solver import LinearSolver
from solver.quadratic_solver import QuadraticSolver
from solver.cubic_solver import CubicSolver
from solver.polynomial_solver import PolynomialSolver
from solver.trigonometry_solver import TrigonometrySolver
from solver.logarithm_solver import LogarithmSolver
from solver.exponential_solver import ExponentialSolver
from solver.integration_solver import IntegrationSolver
from solver.differentiation_solver import DifferentiationSolver
from solver.matrix_solver import MatrixSolver
from solver.system_solver import SystemSolver


class NativeSolver:

    def __init__(self):

        self.solvers = {

            "linear_equation": LinearSolver(),

            "quadratic": QuadraticSolver(),

            "cubic": CubicSolver(),

            "polynomial": PolynomialSolver(),

            "trigonometry": TrigonometrySolver(),

            "logarithm": LogarithmSolver(),

            "exponential": ExponentialSolver(),

            "integration": IntegrationSolver(),

            "differentiation": DifferentiationSolver(),

            "matrix": MatrixSolver(),

            "linear_system": SystemSolver(),

        }

    def solve(
        self,
        parsed,
        concept,
    ):

        solver = self.solvers.get(
            concept.name
        )

        if solver is None:

            return {

                "success": False,

                "solver": "native",

                "reason": "unsupported",

            }

        result = solver.solve(parsed)

        result["solver"] = "native"

        return result