from pathlib import Path

import numpy as np
import requests

from llm import llm

EMDED_MODEL = "nomic-embed-text"
MIN_SCORE = 0.70

POLICY_FILE = Path(__file__).with_name("policy.txt")
CHUNKS = [line.strip() for line in POLICY_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
_chunk_vectors = None

def embed(texts, attempts=3):
    last = None
    for attempt in range(attempts):
        r = requests.post(
            "http://127.0.0.1:11434/api/embed",
            json={"model": EMDED_MODEL, "input": texts, "keep_alive": "30m"},
            timeout=120,
        )
        r.raise_for_status()
        data = r.json()
        vectors = np.array(data.get("embeddings", []), dtype=float)
        if vectors.ndim == 2 and vectors.shape[0] == len(texts):
            norms = np.linalg.norm(vectors, axis=1, keepdims=True)
            return vectors / norms  # unit length, so dot product = cosine similarity
        last = data
        time.sleep(2)
    raise RuntimeError(f"Unexpected embedding response after {attempts} tries: {str(last)[:300]}")

def get_chunk_vectors():
    global _chunk_vectors
    if _chunk_vectors is None:
        _chunk_vectors = embed(["search_document: " + c for c in CHUNKS])
    return _chunk_vectors

def retrieve(question, k=3):
    query_vector = embed(["search_query: " + question])[0]
    scores = get_chunk_vectors() @ query_vector
    best = np.argsort(-scores)[:k]
    return [(CHUNKS[i], float(scores[i])) for i in best]

def answer_policy(question):
    hits = retrieve(question)
    if hits[0][1] < MIN_SCORE:
        return None
    context = "\n".join(f"- {text}" for text, _ in hits)
    prompt = (
        "You are a helpful shop assistant. Answer the customer's question using only "
        "the shop policy below. If the answer is not in the policy, say you do not know. "
        "Keep the answer to one or two sentences.\n\n"
        f"shop policy:\n{context}\n\nQuestion: {question}"
    )
    return llm(prompt, max_tokens=150).strip()
