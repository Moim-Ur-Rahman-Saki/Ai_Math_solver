from corrector.manager import auto_correct

from solver.sympy_parser import SympyParser
from solver.sympy_solver import SympySolver
from solver.native_solver import NativeSolver

from math_core.manager import normalize_input

parser = SympyParser()

native_solver = NativeSolver()

sympy_solver = SympySolver()


def parse_equations(equations):
    """
    Correct OCR/Text and normalize user input.
    """

    equations = auto_correct(
        equations,
    )

    equations = normalize_input(
        equations,
    )

    return parser.parse(
        equations,
    )


def solve_equations(
    parsed,
    concept,
):

    expr = parsed[0]

    # ----------------------------------
    # Pure Expression
    # ----------------------------------

    if concept.name == "expression":

        return {

            "success": True,

            "solver": "expression",

            "solution": [expr],

        }

    # ----------------------------------
    # Native Solver
    # ----------------------------------

    result = native_solver.solve(
        parsed,
        concept,
    )

    if result.get("success"):

        result["solver"] = "native"

        return result

    # ----------------------------------
    # SymPy Fallback
    # ----------------------------------

    result = sympy_solver.solve(
        parsed,
    )

    if result.get("success"):

        result["solver"] = "sympy"

        return result

    # ----------------------------------
    # LLM Fallback
    # ----------------------------------

    return {

        "success": False,

        "solver": "llm",

        "reason": "fallback_required",

    }