import os
import faiss
import numpy as np
import pickle

INDEX_FILE = "vector_db/data.index"
TEXT_FILE = "vector_db/texts.pkl"


def save_index(vectors, texts):
    os.makedirs("vector_db", exist_ok=True)

    # Remove previous index
    if os.path.exists(INDEX_FILE):
        os.remove(INDEX_FILE)

    if os.path.exists(TEXT_FILE):
        os.remove(TEXT_FILE)

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(vectors.astype(np.float32))

    faiss.write_index(index, INDEX_FILE)

    with open(TEXT_FILE, "wb") as f:
        pickle.dump(texts, f)

    print(f"Indexed {len(texts)} rows.")


def load_index():
    if not os.path.exists(INDEX_FILE):
        return None, []

    index = faiss.read_index(INDEX_FILE)

    with open(TEXT_FILE, "rb") as f:
        texts = pickle.load(f)

    return index, texts


def search(query_vector, k=20):
    index, texts = load_index()

    if index is None:
        return []

    distances, indices = index.search(query_vector.astype(np.float32), k)

    results = []

    for idx in indices[0]:
        if idx == -1:
            continue

        if idx < len(texts):
            results.append(texts[idx])

    return results