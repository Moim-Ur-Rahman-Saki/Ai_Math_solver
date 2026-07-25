from sympy import Eq


def get_variable(equation):

    variables = list(equation.free_symbols)

    if len(variables) != 1:
        return None

    return variables[0]


def normalize_equation(equation):

    if not isinstance(equation, Eq):
        return None

    return equation.lhs - equation.rhs


def get_polynomial(equation):

    variable = get_variable(equation)

    if variable is None:
        return None

    expression = normalize_equation(equation)

    if expression is None:
        return None

    return expression.as_poly(variable)


def get_coefficients(equation):

    poly = get_polynomial(equation)

    if poly is None:
        return None

    return poly.all_coeffs()


def get_degree(equation):

    poly = get_polynomial(equation)

    if poly is None:
        return None

    return poly.degree()



from math import isqrt


def factors(number):

    number = abs(int(number))

    if number == 0:
        return [0]

    result = set()

    for i in range(1, isqrt(number) + 1):

        if number % i == 0:

            result.add(i)
            result.add(number // i)

    return sorted(result)



def evaluate_polynomial(coefficients, x):

    result = 0

    for coefficient in coefficients:

        result = result * x + coefficient

    return result