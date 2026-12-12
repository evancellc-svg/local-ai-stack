# 5. Speed without losing intelligence

Local decode is slow. These levers are lossless or parity-proven; measure each on your hardware.

1. **Verdict-first streaming.** Compute the short verdict deterministically (or generate it first) and stream it in seconds; the full analysis follows. Time-to-first-useful-text is the metric users feel.
2. **Prompt dedupe.** Audit your prompts: grounding blocks often get sent twice by different layers. Removing exact duplicates cuts prefill with zero information loss.
3. **Seat queueing with priority.** One model seat serves everyone; queue in-process, interactive requests ahead of background batch, and fail expired waiters fast instead of letting abandoned calls hold the seat.
4. **Abort on deadline.** Stream the response; at the deadline, close the connection so the server cancels and frees the slot immediately.
5. **Facts-hash cache.** If the underlying facts have not changed within a short window, serve the previous answer labeled with its age. Never cache a decline caused by stale data.
6. **Batch yields to interactive.** Nice/ionice background jobs, stagger heavy work out of interactive hours. RAM headroom beats every flag tweak: swap pressure collapses prefill first.

Rejected until proven on your box: speculative decoding (measure acceptance and end-to-end gain), iGPU offload (can speed prefill while decode gets worse), exotic config flags. Adopt on measured parity-or-better, never on noise.
