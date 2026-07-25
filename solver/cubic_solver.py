from solver.base_solver import BaseSolver
from solver.utils import (
    get_variable,
    get_polynomial,
)


class CubicSolver(BaseSolver):

    def solve(
        self,
        parsed,
    ):

        if len(parsed) != 1:

            return {
                "success": False,
            }

        equation = parsed[0]

        x = get_variable(equation)

        if x is None:

            return {
                "success": False,
            }

        poly = get_polynomial(equation)

        if poly is None:

            return {
                "success": False,
            }

        if poly.degree() != 3:

            return {
                "success": False,
            }

        try:

            a, b, c, d = poly.all_coeffs()

        except Exception:

            return {
                "success": False,
            }

        return {

            "success": False,

            "reason": "native_cubic_not_implemented",

        }