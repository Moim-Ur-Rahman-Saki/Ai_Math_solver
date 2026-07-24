from formatter.algebra_formatter import AlgebraFormatter
from formatter.calculus_formatter import CalculusFormatter
from formatter.matrix_formatter import MatrixFormatter


ALGEBRA = AlgebraFormatter()
CALCULUS = CalculusFormatter()
MATRIX = MatrixFormatter()


def format_solution(
    parsed,
    concept,
    solution,
    step_solution,
):

    if concept.category == "calculus":
        return CALCULUS.format(
            parsed,
            solution,
            step_solution,
        )

    if concept.category == "matrix":
        return MATRIX.format(
            parsed,
            solution,
            step_solution,
        )

    return ALGEBRA.format(
        parsed,
        solution,
        step_solution,
    )