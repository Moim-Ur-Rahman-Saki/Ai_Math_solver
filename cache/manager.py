from cache.storage import CacheStorage
from cache.similarity import CacheSimilarity
from cache.policy import CachePolicy
from cache.models import CacheEntry


class CacheManager:

    def __init__(self):

        self.storage = CacheStorage()
        self.similarity = CacheSimilarity()
        self.policy = CachePolicy()

    def search(self, question):

        entries = self.storage.load()

        for entry in entries:

            if self.similarity.is_match(
                question,
                entry.question,
            ):
                return entry

        return None

    def save(
        self,
        question,
        answer,
        steps,
        solver,
        difficulty,
        verified=True,
    ):

        if not self.policy.should_save(
            solver,
            difficulty,
            verified,
        ):
            return

        entries = self.storage.load()

        entries.append(

            CacheEntry(

                question=question,

                answer=answer,

                steps=steps,

                solver=solver,

                difficulty=difficulty,

                verified=verified,
            )

        )

        self.storage.save(entries)