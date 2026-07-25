from corrector.manager import auto_correct

from solver.sympy_parser import SympyParser
from solver.sympy_solver import SympySolver
from solver.native_solver import NativeSolver


parser = SympyParser()

native_solver = NativeSolver()

sympy_solver = SympySolver()


def parse_equations(equations):
    """
    Correct OCR/Text and parse into SymPy expressions.
    """

    equations = auto_correct(equations)

    return parser.parse(equations)


def solve_equations(
    parsed,
    concept,
):
    """
    Solving Pipeline

    Native Solver
          ↓
    SymPy Solver
          ↓
    LLM Solver (Future)
    """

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

    result = sympy_solver.solve(parsed)

    if result.get("success"):

        result["solver"] = "sympy"

        return result

    # ----------------------------------
    # LLM Fallback (Future)
    # ----------------------------------

    return {

        "success": False,

        "solver": "llm",

        "reason": "fallback_required",

    }