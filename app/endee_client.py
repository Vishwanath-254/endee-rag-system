import numpy as np
from numpy.linalg import norm


def cosine_similarity(a, b):
    return np.dot(a, b) / (norm(a) * norm(b))


def search_vectors(vectors, query_vector, top_k=3):
    scored = []

    for v in vectors:
        score = cosine_similarity(np.array(query_vector), np.array(v["vector"]))
        scored.append((score, v))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [v for _, v in scored[:top_k]]
