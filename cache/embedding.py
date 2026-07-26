from sentence_transformers import SentenceTransformer

from config import DEBUG_MODE


class EmbeddingEngine:

    _model = None

    def __init__(self):

        if EmbeddingEngine._model is None:

            if DEBUG_MODE:
                print("\nLoading Embedding Model...")

            EmbeddingEngine._model = SentenceTransformer(
                "sentence-transformers/all-MiniLM-L6-v2"
            )

            if DEBUG_MODE:
                print("Embedding Model Loaded.\n")

        self.model = EmbeddingEngine._model

    def encode(
        self,
        text: str,
    ):

        return self.model.encode(
            text,
            normalize_embeddings=True,
        )