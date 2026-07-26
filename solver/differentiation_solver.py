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

        # --------------------------------
        # Case 1:
        # Parser preserved Derivative
        # --------------------------------

        if isinstance(
            expression,
            Derivative,
        ):

            answer = expression.doit()

            return {

                "success": True,

                "solution": [answer],

                "solver": "native",

            }

        # --------------------------------
        # Case 2:
        # Parser already evaluated diff()
        # --------------------------------

        return {

            "success": True,

            "solution": [expression],

            "solver": "native",

        }