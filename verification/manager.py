from verification.algebra_verifier import AlgebraVerifier


class VerificationManager:

    def __init__(self):

        self.algebra = AlgebraVerifier()

    def verify(

        self,

        parsed,

        concept,

        solution,

    ):

        return self.algebra.verify(

            parsed,

            solution,

        )