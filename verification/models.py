from dataclasses import dataclass


@dataclass
class VerificationResult:

    verified: bool

    message: str