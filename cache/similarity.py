class CacheSimilarity:

    def is_match(
        self,
        question1: str,
        question2: str,
    ):

        question1 = question1.strip().lower()
        question2 = question2.strip().lower()

        return question1 == question2