import json
from app.embeddings import embed_text

documents = [
    "Endee is a high-performance vector database written in C++.",
    "Vector databases enable semantic search using embeddings.",
    "RAG combines retrieval with language model generation."
]

vectors = []

for i, doc in enumerate(documents):
    vectors.append({
        "id": i,
        "vector": embed_text(doc),
        "metadata": {"text": doc}
    })

with open("data.json", "w") as f:
    json.dump(vectors, f)

print("✅ Documents embedded and stored locally")
