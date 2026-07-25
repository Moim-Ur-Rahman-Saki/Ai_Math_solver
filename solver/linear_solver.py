from sympy import Eq
from solver.utils import (
    get_variable,
)


from solver.base_solver import BaseSolver


class LinearSolver(BaseSolver):

    def solve(
        self,
        parsed,
    ):

        if len(parsed) != 1:

            return {
                "success": False,
            }

        equation = parsed[0]

        if not isinstance(equation, Eq):

            return {
                "success": False,
            }

        lhs = equation.lhs

        rhs = equation.rhs

        variable = get_variable(equation)

        if variable is None:

            return {
                "success": False,
            }

        coeff = lhs.coeff(variable)

        constant = lhs.subs(
            variable,
            0,
        )

        try:

            value = (rhs - constant) / coeff

        except ZeroDivisionError:

            return {
                "success": False,
            }

        return {

            "success": True,

            "solution": [

                {
                    variable: value,
                }

            ],

        }