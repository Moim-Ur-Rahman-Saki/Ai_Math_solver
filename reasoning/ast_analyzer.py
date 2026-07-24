from reasoning.models import MathMetadata


class ASTAnalyzer:

    def analyze(self, parsed_equations):

        metadata = MathMetadata()

        metadata.equation_count = len(parsed_equations)

        metadata.expressions = parsed_equations

        variables = set()

        for equation in parsed_equations:

            variables.update(equation.free_symbols)

        metadata.variables = sorted(
            [str(v) for v in variables]
        )

        return metadata