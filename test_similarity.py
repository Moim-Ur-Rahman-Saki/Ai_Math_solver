from cache.similarity import SimilarityEngine

engine = SimilarityEngine()

pairs = [

    ("2*x+5=15", "2*x+5=15"),

    ("2*x+5=15", "Solve 2*x+5=15"),

    ("2*x+5=15", "x^2+5*x+6=0"),

]

for first, second in pairs:

    score = engine.similarity(first, second)

    print()

    print(first)

    print(second)

    print("Similarity:", score)