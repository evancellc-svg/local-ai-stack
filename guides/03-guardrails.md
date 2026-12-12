# 3. Guardrails

Guardrails are deterministic code around the model. They are features, not censorship — they are what make a local system safe to rely on.

- **Grounding**: every factual answer is built from retrieved passages or live tool output placed in the prompt. Missing or stale data = a plain decline naming what failed, never generic filler.
- **Fail-closed declines**: when inputs are unusable, output "unavailable" with the reason. Never substitute a plausible default number.
- **Claim verification**: extract numbers and named claims from the draft answer; check each against the retrieved/tool data; strip sentences that do not bind to a source. Verify semantics, not just digits — a correct number attached to the wrong thing is still wrong.
- **Knowability stamps**: log, for every decision or answer, when it was made, what inputs it used, and a hash of those inputs. Later, you can prove what the system knew and when — and detect lookahead if an input postdates the decision.
- **Structure completeness**: if an output recommends an action, require the full structure (what, size, risk, invalidation) or label it watch-only. A score without a structure is not a recommendation.
- **Verdict-first format**: lead with a two-to-three-sentence plain-English verdict, then evidence, then "what would change this." Accurate but unreadable has not met the bar.
