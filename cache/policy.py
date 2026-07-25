class CachePolicy:

    def should_save(
        self,
        solver: str,
        difficulty: str,
        verified: bool,
    ):

        # Never save unverified solutions
        if not verified:
            return False

        # Always save LLM solutions
        if solver == "llm":
            return True

        # Save only Hard SymPy solutions
        if solver == "sympy" and difficulty == "Hard":
            return True

        # Native solver -> Don't save
        # Easy/Medium SymPy -> Don't save
        return False