from dataclasses import dataclass, field


@dataclass
class StepSolution:
    steps: list[str] = field(default_factory=list)