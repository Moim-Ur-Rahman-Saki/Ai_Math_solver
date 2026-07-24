from dataclasses import dataclass, field


@dataclass
class FormattedResponse:
    problem: str
    steps: list[str] = field(default_factory=list)
    answer: str = ""