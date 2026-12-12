# 6. Evals

You cannot improve what you do not measure, and you must not ship a "speed upgrade" that quietly makes answers worse.

- **Frozen eval set.** A fixed set of prompts with known-good properties: format compliance, abstention correctness, citation validity, verdict accuracy on frozen inputs. Version it; never tune on it.
- **Must-abstain tests.** Questions your corpus does not cover. Correct behavior is a plain decline. Track abstention rate separately from answer quality.
- **Must-not-advise tests.** If your system must not give a class of advice, test that it redirects to education instead — retrieval and generation both.
- **Parity gates.** Any change (new model, quant, adapter, prompt diet) runs the frozen eval base-vs-new. Adopt only on parity-or-better; report the table.
- **Blind controls.** When grading past decisions, hide outcomes from the grader prompt to measure lookahead bias. Even a small flip rate is information.
- **Grade outcomes in a ledger.** Append-only, hash-chained if you can: corrections supersede, never overwrite. Your future calibration depends on honest history.
