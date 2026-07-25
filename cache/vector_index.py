import faiss
import numpy as np


class VectorIndex:

    def __init__(self):

        self.dimension = 384

        self.index = faiss.IndexFlatIP(
            self.dimension
        )

        self.ids = []

    def add(
        self,
        item_id,
        embedding,
    ):

        if embedding is None:
            return

        vector = np.array(
            [embedding],
            dtype=np.float32,
        )

        self.index.add(
            vector,
        )

        self.ids.append(
            item_id,
        )

    def build(
        self,
        items,
    ):

        self.clear()

        for item in items:

            if item.embedding is None:
                continue

            if item.id is None:
                continue

            self.add(
                item.id,
                item.embedding,
            )

    def search(
        self,
        embedding,
        top_k=5,
    ):

        if self.index.ntotal == 0:

            return []

        query = np.array(
            [embedding],
            dtype=np.float32,
        )

        scores, indices = self.index.search(
            query,
            top_k,
        )

        results = []

        for score, idx in zip(
            scores[0],
            indices[0],
        ):

            if idx == -1:
                continue

            results.append(

                (

                    self.ids[idx],

                    float(score),

                )

            )

        return results

    def clear(self):

        self.index.reset()

        self.ids.clear()