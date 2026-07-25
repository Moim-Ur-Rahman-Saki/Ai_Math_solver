import numpy as np

from cache.embedding import EmbeddingEngine
from cache.models import CacheItem, SearchResult


class SimilarityEngine:

    def __init__(self):

        self.embedding = EmbeddingEngine()

    def similarity(
        self,
        query_embedding,
        stored_embedding,
    ):

        return float(
            np.dot(
                query_embedding,
                stored_embedding,
            )
        )

    def search(
        self,
        question: str,
        items: list[CacheItem],
    ):

        # Generate query embedding only once
        query_embedding = self.embedding.encode(question)

        best_item = None
        best_score = 0.0

        for item in items:

            if item.embedding is None:
                continue

            stored_embedding = np.array(item.embedding)

            score = self.similarity(
                query_embedding,
                stored_embedding,
            )

            if score > best_score:

                best_score = score
                best_item = item

        return SearchResult(

            found=best_score >= 0.85,

            item=best_item,

            similarity=best_score,

        )