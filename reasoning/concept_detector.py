from reasoning.models import (
    MathMetadata,
    MathFeatures,
    MathConcept,
)


class ConceptDetector:

    def detect(
        self,
        metadata: MathMetadata,
        features: MathFeatures,
        raw_text: str = "",
        expression_type: str = "expression",
    ):

        text = raw_text.lower()

        # ==========================================
        # Raw Input Detection (Highest Priority)
        # ==========================================

        if any(word in text for word in [
            "integrate",
            "integral",
            "∫",
        ]):
            return MathConcept(
                name="integration",
                category="calculus",
                confidence=1.0,
            )

        if any(word in text for word in [
            "differentiate",
            "derivative",
            "diff",
            "d/d",
        ]):
            return MathConcept(
                name="differentiation",
                category="calculus",
                confidence=1.0,
            )

        if any(word in text for word in [
            "limit",
            "lim",
        ]):
            return MathConcept(
                name="limit",
                category="calculus",
                confidence=1.0,
            )

        if any(word in text for word in [
            "matrix",
        ]):
            return MathConcept(
                name="matrix",
                category="linear_algebra",
                confidence=1.0,
            )

        # ==========================================
        # Expression Type
        # ==========================================

        if expression_type == "derivative":
            return MathConcept(
                name="differentiation",
                category="calculus",
                confidence=1.0,
            )

        if expression_type == "integration":
            return MathConcept(
                name="integration",
                category="calculus",
                confidence=1.0,
            )

        if expression_type == "matrix":
            return MathConcept(
                name="matrix",
                category="linear_algebra",
                confidence=1.0,
            )

        # ==========================================
        # Expression (NOT Equation)
        # ==========================================

        if expression_type == "expression":

            if features.has_trigonometry:
                return MathConcept(
                    name="trigonometry",
                    category="trigonometry",
                    confidence=1.0,
                )

            if features.has_logarithm:
                return MathConcept(
                    name="logarithm",
                    category="algebra",
                    confidence=1.0,
                )

            if features.has_exponential:
                return MathConcept(
                    name="exponential",
                    category="algebra",
                    confidence=1.0,
                )

            return MathConcept(
                name="expression",
                category="expression",
                confidence=1.0,
            )

        # ==========================================
        # Equation Feature Detection
        # ==========================================

        if metadata.equation_count > 1:
            return MathConcept(
                name="linear_system",
                category="algebra",
                confidence=1.0,
            )

        degree = features.degree

        if degree == 1:
            return MathConcept(
                name="linear_equation",
                category="algebra",
                confidence=1.0,
            )

        if degree == 2:
            return MathConcept(
                name="quadratic",
                category="algebra",
                confidence=1.0,
            )

        if degree == 3:
            return MathConcept(
                name="cubic",
                category="algebra",
                confidence=1.0,
            )

        if degree > 3:
            return MathConcept(
                name="polynomial",
                category="algebra",
                confidence=1.0,
            )

        # ==========================================
        # Unknown
        # ==========================================

        return MathConcept(
            name="unknown",
            category="unknown",
            confidence=0.0,
        )