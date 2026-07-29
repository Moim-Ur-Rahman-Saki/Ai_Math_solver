from sympy import Eq

from reasoning.models import MathMetadata


class ASTAnalyzer:

    def analyze(self, parsed_equations):

        metadata = MathMetadata()

        metadata.equation_count = 0

        metadata.expressions = parsed_equations

        variables = set()

        for expression in parsed_equations:

            if isinstance(expression, Eq):
                metadata.equation_count += 1

            variables.update(
                expression.free_symbols
            )

        metadata.variables = sorted(
            str(v)
            for v in variables
        )

        return metadata