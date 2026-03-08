import json
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = []
vectors = None

def build_vector_store():
    global documents, vectors
    
    with open("docs.json", "r") as f:
        data = json.load(f)

    documents = [doc["content"] for doc in data]

    vectors = model.encode(documents)

    return documents, vectors


def retrieve_context(query, top_k=3):
    global documents, vectors

    query_vector = model.encode([query])

    similarities = np.dot(vectors, query_vector.T).flatten()

    top_indices = similarities.argsort()[-top_k:][::-1]

    results = [documents[i] for i in top_indices]

    return results