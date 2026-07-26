from reasoning.models import (
    ReasoningPlan,
    ExecutionPlan,
)
from reasoning.expression_analyzer import ExpressionAnalyzer


class Planner:

    def __init__(self):

        self.analyzer = ExpressionAnalyzer()

    def create_plan(
        self,
        metadata,
        concept,
        raw_text="",
    ):

        # ----------------------------
        # Old Reasoning Plan
        # ----------------------------

        plan = ReasoningPlan()

        match concept.name:

            case "linear_equation":

                plan.steps = [
                    "simplify_equation",
                    "isolate_variable",
                    "verify_solution",
                ]

            case "quadratic":

                plan.steps = [
                    "identify_coefficients",
                    "calculate_discriminant",
                    "find_roots",
                    "verify_solution",
                ]

            case "cubic":

                plan.steps = [
                    "identify_polynomial_degree",
                    "normalize_equation",
                    "apply_cubic_solver",
                    "verify_solution",
                ]

            case "integration":

                plan.steps = [
                    "identify_integrand",
                    "apply_integration_rule",
                    "simplify_result",
                ]

            case "differentiation":

                plan.steps = [
                    "identify_function",
                    "apply_derivative_rule",
                    "simplify_result",
                ]

            case "trigonometry":

                plan.steps = [
                    "identify_trigonometric_function",
                    "apply_trigonometric_identity",
                    "solve_equation",
                    "verify_solution",
                ]

            case "logarithm":

                plan.steps = [
                    "simplify_logarithm",
                    "solve_equation",
                    "verify_solution",
                ]

            case "exponential":

                plan.steps = [
                    "simplify_exponential",
                    "solve_equation",
                    "verify_solution",
                ]

            case "matrix":

                plan.steps = [
                    "identify_matrix_operation",
                    "perform_operation",
                    "verify_result",
                ]

            case _:

                plan.steps = [
                    "analyze_expression",
                    "solve",
                ]

        # ----------------------------
        # Planner 2.0
        # ----------------------------

        execution = ExecutionPlan()

        if metadata.expressions:

            execution.concepts = self.analyzer.extract_concepts(
                metadata.expressions[0],
                raw_text,
            )

            priority = [
                "polynomial",
                "power",
                "logarithm",
                "exponential",
                "trigonometry",
                "differentiation",
                "integration",
            ]

            execution.execution_order = [

                item

                for item in priority

                if item in execution.concepts

            ]

        return plan, execution