from reasoning.models import (
    MathConcept,
    ReasoningPlan,
)


class Planner:

    def create_plan(self, concept: MathConcept) -> ReasoningPlan:

        # Linear Equation
        if concept.name == "linear_equation":

            return ReasoningPlan(
                steps=[
                    "simplify_equation",
                    "isolate_variable",
                    "verify_solution",
                ]
            )

        # Linear System
        elif concept.name == "linear_system":

            return ReasoningPlan(
                steps=[
                    "identify_variables",
                    "form_equations",
                    "solve_system",
                    "verify_solution",
                ]
            )

        # Quadratic Equation
        elif concept.name == "quadratic":

            return ReasoningPlan(
                steps=[
                    "identify_coefficients",
                    "calculate_discriminant",
                    "find_roots",
                    "verify_solution",
                ]
            )

        # Cubic Equation
        elif concept.name == "cubic":

            return ReasoningPlan(
                steps=[
                    "identify_polynomial_degree",
                    "normalize_equation",
                    "apply_cubic_solver",
                    "verify_solution",
                ]
            )

        # Higher Degree Polynomial
        elif concept.name == "polynomial":

            return ReasoningPlan(
                steps=[
                    "identify_polynomial_degree",
                    "simplify_expression",
                    "factor_or_reduce",
                    "solve",
                    "verify_solution",
                ]
            )

        # Trigonometry
        elif concept.name == "trigonometry":

            return ReasoningPlan(
                steps=[
                    "identify_trigonometric_function",
                    "apply_trigonometric_identity",
                    "solve_equation",
                    "verify_solution",
                ]
            )

        # Logarithm
        elif concept.name == "logarithm":

            return ReasoningPlan(
                steps=[
                    "simplify_logarithm",
                    "solve_equation",
                    "verify_solution",
                ]
            )

        # Exponential
        elif concept.name == "exponential":

            return ReasoningPlan(
                steps=[
                    "simplify_exponential",
                    "solve_equation",
                    "verify_solution",
                ]
            )

        # Integration
        elif concept.name == "integration":

            return ReasoningPlan(
                steps=[
                    "identify_integrand",
                    "apply_integration_rule",
                    "simplify_result",
                ]
            )

        # Differentiation
        elif concept.name == "differentiation":

            return ReasoningPlan(
                steps=[
                    "identify_function",
                    "apply_derivative_rule",
                    "simplify_result",
                ]
            )

        # Matrix
        elif concept.name == "matrix":

            return ReasoningPlan(
                steps=[
                    "identify_matrix_operation",
                    "perform_matrix_operation",
                    "verify_result",
                ]
            )

        # Unknown
        return ReasoningPlan(
            steps=[
                "analyze_expression",
                "solve",
            ]
        )