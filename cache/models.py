from dataclasses import dataclass, field
from typing import List
from datetime import datetime


@dataclass
class CacheItem:

    id: int | None = None

    question: str = ""

    answer: str = ""

    steps: List[str] = field(default_factory=list)

    embedding: List[float] | None = None

    solver: str = ""

    difficulty: str = ""

    verified: bool = False

    created_at: str = field(
        default_factory=lambda: datetime.now().isoformat()
    )


@dataclass
class SearchResult:

    found: bool

    item: CacheItem | None = None

    similarity: float = 0.0