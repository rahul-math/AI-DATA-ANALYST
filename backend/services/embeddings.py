from sentence_transformers import SentenceTransformer
import numpy as np

_model = None


def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")

    return _model


def create_embeddings(texts, batch_size=32):
    model = get_model()

    embeddings = []

    for i in range(0, len(texts), batch_size):
        batch = texts[i:i + batch_size]

        vectors = model.encode(
            batch,
            batch_size=batch_size,
            convert_to_numpy=True,
            show_progress_bar=False,
        )

        embeddings.append(vectors)

    return np.vstack(embeddings)