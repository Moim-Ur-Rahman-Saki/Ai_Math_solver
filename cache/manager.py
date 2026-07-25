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

        # Load all cache items
        self.items = self.storage.load()

        # Build FAISS index
        self.index.build(
            self.items,
        )

    def search(
        self,
        question: str,
    ):

        if len(self.items) == 0:
            return None

        query_embedding = self.embedding.encode(
            question,
        )

        # -----------------------------
        # FAISS Search
        # -----------------------------

        results = self.index.search(
            query_embedding,
            top_k=5,
        )

        print("\n========== FAISS RESULTS ==========")
        print(results)

        if results:

            best_id, best_score = results[0]

            print(f"Best Score: {best_score:.4f}")

            if best_score >= 0.85:

                for item in self.items:

                    if item.id == best_id:

                        print("Using FAISS Cache\n")

                        return item

        # -----------------------------
        # Fallback
        # -----------------------------

        print("Using SimilarityEngine Fallback...\n")

        result = self.similarity.search(
            question,
            self.items,
        )

        if result.found:

            return result.item

        return None

    def save(
        self,
        question,
        answer,
        steps,
        solver,
        difficulty,
        verified,
    ):

        embedding = self.embedding.encode(
            question,
        ).tolist()

        item = CacheItem(

            question=question,

            answer=answer,

            steps=steps,

            embedding=embedding,

            solver=solver,

            difficulty=difficulty,

            verified=verified,

        )

        if not self.policy.should_save(item):

            return False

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

        print(f"Saved to Cache (ID={row_id})")

        return True

    def clear(self):

        self.storage.clear()

        self.items.clear()

        self.index.clear()