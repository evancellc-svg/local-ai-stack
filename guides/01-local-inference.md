# 1. Local inference

Two solid ways to run a model locally:

- **Ollama** — easiest start. `ollama pull qwen3:4b`, then `ollama run qwen3:4b`. Serves an HTTP API on localhost.
- **llama.cpp** — most control. `llama-server -m model.gguf --port 8080` exposes an OpenAI-compatible endpoint. You choose context size, KV cache type, threads, and mmap behavior.

## GGUF and quants, plainly

GGUF is the file format llama.cpp loads. A "quant" is a compressed version of the model weights:

- Higher bits (Q8, Q6) = closer to original quality, more RAM.
- Lower bits (Q4, IQ2) = smaller, faster to load, some quality loss.
- MoE models (mixture of experts) only activate part of the network per token, so a 35B MoE can decode like a much smaller model while using 35B worth of RAM. That trade is often worth it on CPU.

Rule of thumb: pick the largest quant that fits in RAM **with headroom** for your OS, vector DB, and context. A model that swaps is slower than a smaller model that fits.

## Model picks by RAM (examples, verify current releases)

- 8 GB: 4B-class instruct model
- 16 GB: 8–14B instruct model
- 32 GB: 35B MoE at IQ2/Q3-class quant, plus a small 4B "quick" model for tagging and routing

Run two seats: a **deep** model for interpretation and a **quick** model for classification, tagging, and routing. Route by task, not by habit.

## Settings that matter

- Context size: enough for your retrieved passages plus answer; bigger is not free (KV cache RAM).
- KV cache quantization (e.g. q8_0) saves RAM with minimal quality cost.
- Threads: match physical cores; more threads than cores usually hurts.
- Measure decode tok/s and prefill tok/s separately. They bottleneck different workloads.
