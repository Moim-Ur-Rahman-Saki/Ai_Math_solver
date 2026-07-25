from cache.manager import CacheManager


cache = CacheManager()

cache.save(
    question="2*x+5=15",
    answer="x = 5",
    steps=[
        "Subtract 5",
        "Divide by 2",
    ],
    solver="llm",
    difficulty="Easy",
)

entry = cache.search("2*x+5=15")

print(entry)