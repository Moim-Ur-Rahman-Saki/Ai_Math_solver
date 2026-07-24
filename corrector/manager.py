from corrector.candidate_generator import CandidateGenerator
from corrector.scorer import CandidateScorer

generator = CandidateGenerator()
scorer = CandidateScorer()


def auto_correct(equations):

    candidates = generator.generate(equations)

    best_candidate = scorer.score(candidates)

    return best_candidate