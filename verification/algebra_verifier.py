from verification.models import VerificationResult


class AlgebraVerifier:

    def verify(
        self,
        parsed,
        solution,
    ):

        if not solution["success"]:

            return VerificationResult(
                False,
                "No solution.",
            )

        try:

            for equation in parsed:

                for sol in solution["solution"]:

                    if equation.subs(sol) != True:

                        return VerificationResult(

                            False,

                            "Verification failed.",

                        )

            return VerificationResult(

                True,

                "Verified.",

            )

        except Exception:

            return VerificationResult(

                False,

                "Verification error.",

            )