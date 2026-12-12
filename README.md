# Local AI Stack

Build a private AI system that runs on your own hardware: a local language model, a searchable knowledge base over your own documents, guardrails that keep answers honest, and an agent layer with real safety controls. No subscription, no data leaving your home, $0 marginal cost per question.

This is an educational, from-scratch guide to an architecture pattern. It is not financial advice, and it makes no performance claims. A local 35B model is not a frontier cloud model — see [Honest limitations](#honest-limitations) before you start.

## Architecture

```mermaid
flowchart LR
    U[You] --> A[Agent layer<br/>allowlists, kill switch]
    A --> G[Guardrails<br/>grounding, abstention, citations]
    G --> R[RAG knowledge base<br/>Qdrant + embeddings]
    G --> L[Local LLM seat<br/>llama.cpp / Ollama]
    L --> G
    G --> U
    R -.retrieved passages.-> G
```

The pattern in one sentence: **deterministic code computes and retrieves; the model interprets and explains; guardrails decide what is allowed to ship.**

## Hardware guidance (honest)

| RAM | What fits | What to expect |
|---|---|---|
| 8 GB | 4B-class models, small quants | Fast, useful for tagging/summaries, weak reasoning |
| 16 GB | 8–14B models | Good general assistant |
| 32 GB | 35B MoE at ~2-bit quant (IQ2-class GGUF) | Strong grounded interpretation; ~10 tok/s decode on a modern laptop CPU/iGPU |
| 64 GB+ | Larger quants / dense models | Better quality headroom, less swap pressure |

- **RAM is the ceiling.** If your model plus OS plus vector DB exceed RAM, swap will collapse your speed. Budget headroom.
- **Decode speed is the wall** for long answers. A 1,000-token answer at 10 tok/s takes 100 seconds. Design for it: stream a short verdict first, details after.
- CPU-only works. An iGPU can help prefill (reading the prompt) but may not help decode. Measure on your machine; do not trust marketing numbers.

## Cost, honestly

Local inference costs electricity and the hardware you already own. Cloud APIs cost per token and can change price, limits, or policy. Local wins for high-volume routine work and privacy. Cloud still wins for the hardest reasoning. Many people run ~80% local and keep cloud for rare giant jobs. That is a reasonable split, not a religion.

## Guides

1. [Local inference](guides/01-local-inference.md) — llama.cpp + Ollama, GGUF quants, model picks by RAM
2. [RAG knowledge base](guides/02-rag-knowledge-base.md) — Qdrant + embeddings, chunking, abstention, citations
3. [Guardrails](guides/03-guardrails.md) — grounding, fail-closed declines, claim verification, knowability stamps
4. [Agent layer](guides/04-agent-layer.md) — tool use, allowlists, kill switch, read-only tools
5. [Speed](guides/05-speed.md) — prompt dedupe, verdict-first streaming, seat queueing, caching
6. [Evals](guides/06-evals.md) — frozen eval sets, parity gates, must-abstain tests
7. [Privacy & security](guides/07-privacy-security.md) — secrets, supply-chain caution

## Example code

- [`examples/chat_local.py`](examples/chat_local.py) — talk to a local model
- [`examples/rag_query.py`](examples/rag_query.py) — RAG query with abstention
- [`examples/seat_gate.py`](examples/seat_gate.py) — one-seat queue with interactive priority

## Honest limitations

- A local 35B model does **not** rival frontier cloud models at open-ended reasoning. It shines at grounded interpretation: give it retrieved facts and a tight format, and it explains well.
- Long answers are slow. Design interfaces around streaming and short-first output.
- RAM/swap pressure is the usual failure mode, not the model.
- Fine-tuning can teach format and abstention behavior. It should not bake in facts — facts belong in the retrievable knowledge base where they are auditable and updatable.
- "Uncensored" random model files are a supply-chain risk. Download from the model author's official repo, verify hashes where provided, and keep your own guardrails regardless of the base model.

## License

MIT. See [LICENSE](LICENSE).
