from dataclasses import dataclass, field


@dataclass
class MathSolution:

    success: bool

    problem: str = ""

    steps: list[str] = field(
        default_factory=list
    )

    answer: str = ""

    verification: str = ""

    solver: str = ""

    concept: str = ""

    difficulty: str = ""

    verified: bool = False