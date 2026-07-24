class CandidateScorer:

    def score(self, candidates):

        if not candidates:
            return None

        # আপাতত প্রথম candidate-টাই return করবে
        return candidates[0]