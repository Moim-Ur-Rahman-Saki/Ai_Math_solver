from dataclasses import dataclass, field


@dataclass
class CacheEntry:

    question: str

    answer: str

    steps: list[str] = field(default_factory=list)

    solver: str = ""

    difficulty: str = ""

    verified: bool = False