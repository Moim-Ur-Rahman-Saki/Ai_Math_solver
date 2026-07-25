from sympy import Derivative

from solver.base_solver import BaseSolver


class DifferentiationSolver(BaseSolver):

    def solve(self, parsed):

        if not parsed:
            return {
                "success": False,
                "solution": [],
            }

        expression = parsed[0]

        if not isinstance(expression, Derivative):
            return {
                "success": False,
                "solution": [],
            }

        answer = expression.doit()

        return {
            "success": True,
            "solution": [answer],
            "solver": "sympy",
        }