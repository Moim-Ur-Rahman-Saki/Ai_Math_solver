from sympy import solve


class SympySolver:

    def solve(self, equations):

        solution = solve(equations, dict=True)

        if not solution:

            return {
                "success": False,
                "solution": [],
                "solver": "sympy",
            }

        return {
            "success": True,
            "solution": solution,
            "solver": "sympy",
        }