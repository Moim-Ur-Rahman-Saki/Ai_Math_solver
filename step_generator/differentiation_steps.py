from sympy import (
    Derivative,
    sin,
    cos,
    tan,
    log,
    exp,
    Mul,
    Pow,
    simplify,
)

from step_generator.base_step_generator import BaseStepGenerator
from step_generator.models import StepSolution
from step_generator.expression_utils import split_terms

from output.math_formatter import format_math


class DifferentiationSteps(BaseStepGenerator):

    def generate(self, parsed, solution):

        if not parsed:
            return StepSolution()

        expression = parsed[0]

        if not isinstance(expression, Derivative):
            return StepSolution()

        variable = expression.variables[0]

        function = expression.expr

        terms = split_terms(function)

        steps = []

        # ---------------------------------
        # Given
        # ---------------------------------

        steps.append(
            "Given function:\n\n"
            f"f({variable}) = {format_math(function)}"
        )

        # ---------------------------------
        # Sum Rule
        # ---------------------------------

        if len(terms) > 1:

            steps.append(
                "Apply the Sum Rule.\n\n"
                "Differentiate each term separately."
            )

        # ---------------------------------
        # Individual Rules
        # ---------------------------------

        for term in terms:

            steps.append(
                self.explain_rule(
                    term,
                    variable,
                )
            )

        # ---------------------------------
        # Combine
        # ---------------------------------

        if len(terms) > 1:

            combined = 0

            for term in terms:
                combined += term.diff(variable)

            combined = simplify(combined)

            steps.append(
                "Combine like terms.\n\n"
                f"{format_math(combined)}"
            )

        # ---------------------------------
        # Final
        # ---------------------------------

        if solution.get("success"):

            answer = simplify(solution["solution"][0])

            steps.append(
                "Therefore,\n\n"
                f"f'({variable}) = {format_math(answer)}"
            )

        else:

            steps.append(
                "Unable to differentiate."
            )

        return StepSolution(steps=steps)

    # =====================================================
    # Helpers
    # =====================================================

    def explain_rule(self, term, variable):
        """
        Picks the correct rule explanation for a single term and
        returns the formatted step text. Order matters: more specific
        rules (constant, chain, product) are checked before the
        generic power-rule fallback.
        """

        derivative = simplify(term.diff(variable))

        # ----------------------------
        # Constant Rule
        # ----------------------------

        if term.is_Number:

            return (
                "Apply the Constant Rule.\n\n"
                f"d/d{variable}({format_math(term)}) = 0"
            )

        # ----------------------------
        # Product Rule
        # (checked early: a product of two non-constant factors,
        # e.g. x*sin(x), needs the Product Rule regardless of what
        # functions appear inside it)
        # ----------------------------

        if isinstance(term, Mul) and len(
            [f for f in term.args if not f.is_Number]
        ) > 1:

            return (
                "Apply the Product Rule.\n\n"
                f"d/d{variable}({format_math(term)}) = "
                f"{format_math(derivative)}"
            )

        # ----------------------------
        # Chain Rule
        # (a Pow whose base is itself an expression in `variable`,
        # e.g. (x**2 + 1)**3, or a trig/log/exp function whose
        # argument is not just `variable` itself, e.g. sin(3*x))
        # ----------------------------

        chain_inner = self._chain_rule_inner(term, variable)

        if chain_inner is not None:

            return (
                "Apply the Chain Rule.\n\n"
                f"Let u = {format_math(chain_inner)}\n\n"
                f"d/d{variable}({format_math(term)}) = "
                f"{format_math(derivative)}"
            )

        # ----------------------------
        # Trigonometric Rule
        # ----------------------------

        if term.has(sin) or term.has(cos) or term.has(tan):

            return (
                "Apply the Trigonometric Rule.\n\n"
                f"d/d{variable}({format_math(term)}) = "
                f"{format_math(derivative)}"
            )

        # ----------------------------
        # Logarithmic Rule
        # ----------------------------

        if term.has(log):

            return (
                "Apply the Logarithmic Rule.\n\n"
                f"d/d{variable}({format_math(term)}) = "
                f"{format_math(derivative)}"
            )

        # ----------------------------
        # Exponential Rule
        # ----------------------------

        if term.has(exp):

            return (
                "Apply the Exponential Rule.\n\n"
                f"d/d{variable}({format_math(term)}) = "
                f"{format_math(derivative)}"
            )

        # ----------------------------
        # Power Rule (fallback)
        # ----------------------------

        return (
            "Apply the Power Rule.\n\n"
            f"d/d{variable}({format_math(term)}) = "
            f"{format_math(derivative)}"
        )

    def _chain_rule_inner(self, term, variable):
        """
        Returns the "inner" expression u for a chain-rule composition,
        or None if `term` is not a clean composition of an outer
        function with an inner expression in `variable`.

        Examples that return a non-None inner expression:
            (x**2 + 1)**3   -> inner = x**2 + 1
            sin(3*x)        -> inner = 3*x
            exp(x**2)       -> inner = x**2
            log(5*x + 1)    -> inner = 5*x + 1

        Examples that return None (handled by other rules instead):
            x**3            -> plain Power Rule
            sin(x)          -> plain Trigonometric Rule
            5                -> Constant Rule
        """

        if term.is_Pow and term.base != variable and term.base.has(variable):
            return term.base

        if term.func in (sin, cos, tan, log, exp):

            inner = term.args[0]

            if inner != variable and inner.has(variable):
                return inner

        return None