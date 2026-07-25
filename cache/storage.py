import json
from pathlib import Path

from cache.models import CacheEntry


class CacheStorage:

    def __init__(self):

        self.path = Path("cache/data/cache.json")

    def load(self):

        if not self.path.exists():
            return []

        with open(
            self.path,
            "r",
            encoding="utf-8",
        ) as file:

            data = json.load(file)

        entries = []

        for item in data:

            entries.append(
                CacheEntry(**item)
            )

        return entries

    def save(self, entries):

        data = []

        for entry in entries:

            data.append(entry.__dict__)

        with open(
            self.path,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False,
            )