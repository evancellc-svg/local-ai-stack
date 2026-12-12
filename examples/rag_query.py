"""RAG query with abstention: retrieve, threshold, cite or decline.

Requires Qdrant on localhost:6333 and an embedding model via Ollama.
"""
import json, urllib.request

QDRANT = "http://127.0.0.1:6333"
COLLECTION = "knowledge"
MIN_SCORE = 0.60  # tune with must-abstain tests on your corpus

def embed(text):
    body = json.dumps({"model": "nomic-embed-text", "prompt": text}).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/embeddings",
                                 data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["embedding"]

def retrieve(question, limit=5):
    body = json.dumps({"vector": embed(question), "limit": limit,
                       "with_payload": True}).encode()
    req = urllib.request.Request(f"{QDRANT}/collections/{COLLECTION}/points/search",
                                 data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["result"]

def answer_context(question):
    hits = [h for h in retrieve(question) if h["score"] >= MIN_SCORE]
    if not hits:
        return None  # abstain: "not in our knowledge base"
    block = "\n\n".join(
        f"[K{i+1}] ({h['payload'].get('source','?')}) {h['payload'].get('text','')}"
        for i, h in enumerate(hits))
    return ("Answer using only the passages below. Cite as [K#]. "
            "If they do not cover the question, say so plainly.\n\n" + block)

if __name__ == "__main__":
    ctx = answer_context("What does our playbook say about abstention?")
    print(ctx or "Not in our knowledge base.")
