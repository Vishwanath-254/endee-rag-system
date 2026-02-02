import json
from app.embeddings import embed_text
from app.endee_client import search_vectors

with open("data.json", "r") as f:
    VECTORS = json.load(f)

def rag_answer(question: str):
    query_vector = embed_text(question)

    results = search_vectors(
        vectors=VECTORS,
        query_vector=query_vector,
        top_k=3
    )

    context = " ".join([r["metadata"]["text"] for r in results])

    # Simple deterministic answer (no API)
    return f"Based on the knowledge base: {context}"
