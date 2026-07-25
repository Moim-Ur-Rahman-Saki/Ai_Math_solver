from corrector.candidate_generator import CandidateGenerator
from corrector.scorer import CandidateScorer
from corrector.input_cleaner import InputCleaner


generator = CandidateGenerator()

scorer = CandidateScorer()

cleaner = InputCleaner()


def auto_correct(equations):

    # OCR correction
    candidates = generator.generate(equations)

    best_candidate = scorer.score(candidates)

    # Normalize user input
    cleaned = []

    for equation in best_candidate:

        cleaned.append(

            cleaner.clean(
                equation,
            )

        )

    return cleaned