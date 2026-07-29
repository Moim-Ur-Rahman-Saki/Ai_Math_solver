from sympy import Add


def split_terms(expression):
    """
    Split an expression into individual additive terms.

    Example:
    x**4 + 2*x**2 - 7*x + 9

    ->
    [
        x**4,
        2*x**2,
        -7*x,
        9
    ]
    """

    if isinstance(expression, Add):

        terms = list(expression.as_ordered_terms())

        return terms

    return [expression]