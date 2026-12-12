# 2. RAG knowledge base

Retrieval-augmented generation: before the model answers, search your own documents and put the relevant passages in the prompt. The model explains retrieved facts instead of recalling from weights.

## Pieces

- **Embeddings**: a small model (e.g. nomic-embed-text via Ollama) turns text into vectors. Similar meaning = nearby vectors.
- **Vector DB**: Qdrant (Docker, `--restart unless-stopped`) stores vectors + metadata and searches by similarity.
- **Chunking**: split documents into ~1,800-character chunks with ~200 characters overlap. Store source path, title, date, and type as metadata on every chunk.
- **Deterministic IDs**: derive each point ID from source path + chunk index so re-indexing dedupes instead of duplicating.

## The two rules that make RAG trustworthy

1. **Abstention threshold.** If the best match scores below your threshold, the system says "not in our knowledge base" instead of guessing. Tune the threshold with must-abstain test questions (things your corpus does not cover).
2. **Citation discipline.** Passages enter the prompt labeled `[K1]`, `[K2]`, … The model may cite only those labels. A post-check strips or flags any citation that was not retrieved.

## What goes in

Your notes, research reports, playbooks, book chapters, decision logs. What stays out: secrets, credentials, personal data you do not need retrieved. Secret-scan the corpus before indexing.

Knowledge in RAG is **context, not evidence**: it shapes explanation. Live data, when you have it, wins conflicts. Say so in the prompt.
