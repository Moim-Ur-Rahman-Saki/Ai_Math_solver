from sympy import solve


class SympySolver:

    def solve(self, equations):

        try:

            solution = solve(
                equations,
                dict=True,
            )

        except Exception:

            return {

                "success": False,

                "solution": [],

                "solver": "sympy",

                "reason": "sympy_exception",

            }

        if not solution:

            return {

                "success": False,

                "solution": [],

                "solver": "sympy",

                "reason": "no_solution",

            }

        return {

            "success": True,

            "solution": solution,

            "solver": "sympy",

        }