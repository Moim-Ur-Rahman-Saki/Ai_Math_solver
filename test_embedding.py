from cache.embedding import EmbeddingEngine

engine = EmbeddingEngine()

vector = engine.encode(
    "2*x+5=15"
)

print(type(vector))

print(len(vector))

print(vector[:10])