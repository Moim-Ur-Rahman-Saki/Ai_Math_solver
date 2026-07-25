from dataclasses import dataclass, field
from typing import Any


@dataclass
class MathMetadata:
    """
    Raw information collected from parsed SymPy equations.
    """

    equation_count: int = 0

    variables: list[str] = field(default_factory=list)

    expressions: list[Any] = field(default_factory=list)


@dataclass
class MathFeatures:
    """
    Features extracted from metadata.
    """

    degree: int = 0

    has_fraction: bool = False
    has_power: bool = False

    has_trigonometry: bool = False
    has_logarithm: bool = False
    has_exponential: bool = False

    has_integral: bool = False
    has_derivative: bool = False

    has_matrix: bool = False


@dataclass
class MathConcept:
    """
    Identified mathematical concept.
    """

    name: str = ""

    category: str = ""

    confidence: float = 0.0


@dataclass
class ReasoningPlan:
    """
    Steps required to solve the detected math concept.
    """

    steps: list[str] = field(default_factory=list)



from dataclasses import dataclass, field


@dataclass
class ExecutionPlan:

    concepts: list[str] = field(default_factory=list)

    execution_order: list[str] = field(default_factory=list)