from dataclasses import dataclass


@dataclass
class DifficultyResult:
    score: int
    level: str


class DifficultyClassifier:

    def classify(self, score: int) -> DifficultyResult:

        if score <= 5:
            level = "Easy"

        elif score <= 9:
            level = "Medium"

        else:
            level = "Hard"

        return DifficultyResult(
            score=score,
            level=level,
        )