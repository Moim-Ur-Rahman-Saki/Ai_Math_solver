from sympy import (
    Integral,
    Symbol,
    sin,
    cos,
    exp,
    log,
    Pow,
    Mul,
    diff,
    simplify,
    cancel,
    integrate,
)

from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution

from output.math_formatter import format_math


class IntegrationSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        expression = parsed[0]

        if not isinstance(expression, Integral):
            return StepSolution()

        function = expression.function

        variable = expression.variables[0]

        steps = []

        # ---------------------------------
        # Given
        # ---------------------------------

        steps.append(
            "Given integral:\n\n"
            f"∫ {format_math(function)} d{variable}"
        )

        # ---------------------------------
        # Try to detect u-substitution first
        # (covers cases like 2x*cos(x**2))
        # ---------------------------------

        substitution = self._try_substitution(
            function,
            variable,
        )

        if substitution:

            u_expr, du_expr, k, rewritten, integrated_u, u_symbol = substitution

            steps.append(
                "Recognize the Substitution Rule.\n\n"
                f"Let u = {format_math(u_expr)}"
            )

            steps.append(
                "Differentiate u with respect to "
                f"{variable}:\n\n"
                f"du = {format_math(du_expr)} d{variable}"
            )

            steps.append(
                "Rewrite the integral in terms of u:\n\n"
                f"∫ {format_math(rewritten)} d{u_symbol}"
            )

            steps.append(
                "Integrate with respect to u:\n\n"
                f"{format_math(integrated_u)}"
            )

            if solution.get("success"):

                answer = solution["solution"][0]

                steps.append(
                    "Substitute back "
                    f"u = {format_math(u_expr)}:\n\n"
                    f"{format_math(answer)}"
                )

                steps.append(
                    "Add the constant of integration.\n\n"
                    f"{format_math(answer)} + C"
                )

            return StepSolution(steps=steps)

        # ---------------------------------
        # Power Rule
        # ---------------------------------

        if function.is_Pow and function.base == variable:

            exponent = function.exp
            new_exponent = exponent + 1

            steps.append(
                "Apply the Power Rule.\n\n"
                f"∫ {variable}^{format_math(exponent)} d{variable} = "
                f"{variable}^{format_math(new_exponent)} / {format_math(new_exponent)}"
            )

        # ---------------------------------
        # Exponential (e^(k*x) form)
        # ---------------------------------

        elif function.has(exp) and function.is_Pow is False:

            exp_arg = self._get_exp_argument(function)

            if exp_arg is not None and exp_arg.has(variable):

                k = diff(exp_arg, variable)

                if k == 0:
                    k = 1

                if simplify(k - 1) == 0:

                    steps.append(
                        "Apply the Exponential Rule.\n\n"
                        f"∫ e^({format_math(exp_arg)}) d{variable} = "
                        f"e^({format_math(exp_arg)})"
                    )

                else:

                    steps.append(
                        "Apply the Exponential Rule.\n\n"
                        f"∫ e^({format_math(exp_arg)}) d{variable} = "
                        f"e^({format_math(exp_arg)}) / ({format_math(k)})"
                    )

            else:

                steps.append(
                    "Apply the Exponential Rule.\n\n"
                    f"∫ e^{variable} d{variable} = e^{variable}"
                )

        # ---------------------------------
        # Logarithm
        # ---------------------------------

        elif str(function) == f"1/{variable}":

            steps.append(
                "Apply the Logarithmic Rule.\n\n"
                f"∫ 1/{variable} d{variable} = ln|{variable}|"
            )

        # ---------------------------------
        # Trigonometric (direct, no substitution needed)
        # ---------------------------------

        elif function.has(sin):

            steps.append(
                "Apply the Trigonometric Rule.\n\n"
                f"∫ sin({variable}) d{variable} = -cos({variable})"
            )

        elif function.has(cos):

            steps.append(
                "Apply the Trigonometric Rule.\n\n"
                f"∫ cos({variable}) d{variable} = sin({variable})"
            )

        # ---------------------------------
        # Generic fallback
        # ---------------------------------

        else:

            steps.append(
                "Identify the appropriate integration rule."
            )

        # ---------------------------------
        # Compute (non-substitution path)
        # ---------------------------------

        if solution.get("success"):

            answer = solution["solution"][0]

            steps.append(
                "Integrate and simplify.\n\n"
                f"Result: {format_math(answer)}"
            )

            steps.append(
                "Add the constant of integration.\n\n"
                f"{format_math(answer)} + C"
            )

        else:

            steps.append(
                "Unable to integrate."
            )

        return StepSolution(steps=steps)

    # =====================================================
    # Helpers
    # =====================================================

    def _get_exp_argument(self, function):
        """
        Returns the argument of the exp() factor in `function`,
        or None if there isn't a single clean exp() factor.
        """

        if function.func == exp:
            return function.args[0]

        if function.is_Mul:

            for factor in function.args:

                if factor.func == exp:
                    return factor.args[0]

        return None

    def _try_substitution(self, function, variable):
        """
        Attempts to detect a u-substitution pattern:
        function = outer(g(x)) * g'(x) * constant

        Returns a tuple:
            (u_expr, du_expr, k, rewritten_integral, integrated_u, u_symbol)
        or None if no clean substitution pattern is found.
        """

        if not function.is_Mul:
            return None

        u_symbol = Symbol("u")

        factors = function.args

        # Look for an outer function (sin, cos, exp, log, Pow) applied
        # to some inner expression that is NOT just `variable` itself.

        for i, factor in enumerate(factors):

            inner = None

            if factor.func in (sin, cos, exp, log):

                candidate = factor.args[0]

                if candidate != variable and candidate.has(variable):
                    inner = candidate

            elif factor.is_Pow and factor.base.has(variable) and factor.base != variable:

                inner = factor.base

            if inner is None:
                continue

            # Remaining factors (everything except this outer function)
            remaining = Mul(*[f for j, f in enumerate(factors) if j != i])

            du_dx = diff(inner, variable)

            if du_dx == 0:
                continue

            # Check remaining == k * du_dx for some constant k
            ratio = cancel(remaining / du_dx)

            if ratio.has(variable):
                continue  # not a clean match

            k = ratio

            # Build the outer function purely in terms of u
            if factor.func in (sin, cos, exp, log):
                outer_in_u = factor.func(u_symbol)
            else:
                outer_in_u = Pow(u_symbol, factor.exp)

            rewritten = k * outer_in_u if k != 1 else outer_in_u

            integrated_u = integrate(rewritten, u_symbol)

            return (
                inner,
                du_dx,
                k,
                rewritten,
                integrated_u,
                u_symbol,
            )

        return None