from cache.models import CacheItem


class CachePolicy:

    def should_save(
        self,
        item: CacheItem,
    ) -> bool:

        # Temporary:
        # Save everything for testing.

        return True