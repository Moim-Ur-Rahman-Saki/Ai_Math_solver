def synthetic_division(
    coefficients,
    root,
):
    """
    Perform synthetic division.

    coefficients:
        [a, b, c, d]

    Returns

        quotient,
        remainder
    """

    if len(coefficients) < 2:

        return [], None

    quotient = [coefficients[0]]

    for coefficient in coefficients[1:]:

        next_value = coefficient + quotient[-1] * root

        quotient.append(next_value)

    remainder = quotient.pop()

    return quotient, remainder