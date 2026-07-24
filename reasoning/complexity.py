from reasoning.models import (
    MathMetadata,
    MathFeatures,
    ReasoningPlan,
)


class ComplexityAnalyzer:

    def analyze(
        self,
        metadata: MathMetadata,
        features: MathFeatures,
        plan: ReasoningPlan,
    ):

        score = 0

        # Reasoning steps
        score += len(plan.steps)

        # Polynomial degree
        if features.degree > 1:
            score += features.degree - 1

        # Multiple equations
        if metadata.equation_count > 1:
            score += metadata.equation_count - 1

        # Multiple variables
        variable_count = len(metadata.variables)

        if variable_count > 1:
            score += variable_count - 1

        # Feature bonuses
        if features.has_fraction:
            score += 1

        if features.has_power:
            score += 1

        if features.has_trigonometry:
            score += 2

        if features.has_logarithm:
            score += 2

        if features.has_exponential:
            score += 2

        if features.has_matrix:
            score += 2

        if features.has_integral:
            score += 3

        if features.has_derivative:
            score += 3

        return score