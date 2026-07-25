from dataclasses import dataclass

from reasoning.models import (
    MathMetadata,
    MathFeatures,
    MathConcept,
    ReasoningPlan,
)

from formatter.response import FormattedResponse
from verification.models import VerificationResult


@dataclass
class PipelineResponse:

    cache_hit: bool

    cached: object | None

    metadata: MathMetadata | None

    features: MathFeatures | None

    concept: MathConcept | None

    plan: ReasoningPlan | None

    score: int

    difficulty: object | None

    result: dict | None

    formatted: FormattedResponse | None

    verification: VerificationResult | None