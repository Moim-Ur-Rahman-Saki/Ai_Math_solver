from sympy import Integral

from solver.base_solver import BaseSolver


class IntegrationSolver(BaseSolver):

    def solve(self, parsed):

        if not parsed:
            return {
                "success": False,
                "solution": [],
            }

        expression = parsed[0]

        if not isinstance(expression, Integral):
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