"""Talk to a local model via Ollama or llama.cpp (OpenAI-compatible)."""
import json, urllib.request

ENDPOINT = "http://127.0.0.1:11434/api/chat"  # Ollama default
MODEL = "qwen3:4b"  # pick what fits your RAM

def chat(messages, model=MODEL, endpoint=ENDPOINT, timeout=120):
    body = json.dumps({"model": model, "messages": messages, "stream": False}).encode()
    req = urllib.request.Request(endpoint, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)["message"]["content"]

if __name__ == "__main__":
    print(chat([{"role": "user", "content": "Explain embeddings in two sentences."}]))
