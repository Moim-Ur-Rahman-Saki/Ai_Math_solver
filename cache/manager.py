from config import DEBUG_MODE

from cache.models import CacheItem
from cache.storage import CacheStorage
from cache.similarity import SimilarityEngine
from cache.policy import CachePolicy
from cache.embedding import EmbeddingEngine
from cache.vector_index import VectorIndex


class CacheManager:

    def __init__(self):

        self.storage = CacheStorage()

        self.similarity = SimilarityEngine()

        self.policy = CachePolicy()

        self.embedding = EmbeddingEngine()

        self.index = VectorIndex()

        self.items = self.storage.load()

        self.index.build(
            self.items,
        )

    def search(
        self,
        cache_key: str,
    ):

        print("DEBUG: total items loaded =", len(self.items))

        if len(self.items) == 0:
            return None

        query_embedding = self.embedding.encode(
            cache_key,
        )

        results = self.index.search(
            query_embedding,
            top_k=5,
        )
        print("DEBUG: FAISS results =", results)
        if DEBUG_MODE:
            print("\n========== FAISS RESULTS ==========")
            print(results)

        if results:

            best_id, best_score = results[0]
            print(f"DEBUG: FAISS best_score = {best_score}")

            if DEBUG_MODE:
                print(f"Best Score: {best_score:.4f}")

            if best_score >= 0.85:

                for item in self.items:

                    if item.id == best_id:

                        if DEBUG_MODE:
                            print("Using FAISS Cache\n")

                        return item

        if DEBUG_MODE:
            print("Using SimilarityEngine Fallback...\n")
        print("DEBUG: falling back to SimilarityEngine")
        result = self.similarity.search(
            cache_key,
            self.items,
        )
        print(f"DEBUG: SimilarityEngine best_score = {result.similarity}, found = {result.found}")
        if result.found:
            return result.item

        return None

    def save(
        self,
        question,
        cache_key,
        answer,
        steps,
        solver,
        difficulty,
        verified,
    ):

        embedding = self.embedding.encode(
            cache_key,
        ).tolist()

        item = CacheItem(

            question=question,

            cache_key=cache_key,

            answer=answer,

            steps=steps,

            embedding=embedding,

            solver=solver,

            difficulty=difficulty,

            verified=verified,

        )

        if not self.policy.should_save(item):
            print("DEBUG: policy rejected save")
            return False
        print("DEBUG: policy approved save, proceeding...")
        row_id = self.storage.save(
            item,
        )

        item.id = row_id

        self.items.append(
            item,
        )

        self.index.add(
            row_id,
            embedding,
        )

        if DEBUG_MODE:
            print(f"Saved to Cache (ID={row_id})")

        return True

    def clear(self):

        self.storage.clear()

        self.items.clear()

        self.index.clear()