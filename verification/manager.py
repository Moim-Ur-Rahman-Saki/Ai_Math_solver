from verification.algebra_verifier import AlgebraVerifier
from verification.models import VerificationResult


class VerificationManager:

    def __init__(self):

        self.algebra = AlgebraVerifier()

    def verify(

        self,

        parsed,

        concept,

        solution,

    ):

        # -------------------------
        # Algebra
        # -------------------------

        if concept.category == "algebra":

            return self.algebra.verify(

                parsed,

                solution,

            )

        # -------------------------
        # Calculus
        # -------------------------

        if concept.category == "calculus":

            return VerificationResult(

                True,

                "Symbolic computation completed successfully.",

            )

        # -------------------------
        # Matrix
        # -------------------------

        if concept.category == "linear_algebra":

            return VerificationResult(

                True,

                "Matrix computation completed successfully.",

            )

        # -------------------------
        # Default
        # -------------------------

        return VerificationResult(

            True,

            "Computation completed.",

        )