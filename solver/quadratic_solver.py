from math import sqrt

from sympy import Eq

from solver.base_solver import BaseSolver
from solver.utils import (
    get_variable,
    get_polynomial,
)


class QuadraticSolver(BaseSolver):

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

        if poly.degree() != 2:

            return {
                "success": False,
            }

        try:

            a, b, c = poly.all_coeffs()

            a = float(a)
            b = float(b)
            c = float(c)

        except Exception:

            return {
                "success": False,
            }

        discriminant = b * b - 4 * a * c

        if discriminant < 0:

            return {
                "success": False,
            }

        root1 = (-b + sqrt(discriminant)) / (2 * a)
        root2 = (-b - sqrt(discriminant)) / (2 * a)

        if root1.is_integer():
            root1 = int(root1)

        if root2.is_integer():
            root2 = int(root2)

        # Duplicate root হলে একবারই return করবে
        if root1 == root2:

            solution = [
                {
                    x: root1,
                }
            ]

        else:

            solution = [
                {
                    x: root1,
                },
                {
                    x: root2,
                },
            ]

        return {

            "success": True,

            "solution": solution,

        }