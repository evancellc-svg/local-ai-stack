# 7. Privacy & security

- **Local means local.** Bind model and vector-DB ports to localhost or your private network (e.g. Tailscale). Never expose an unauthenticated model endpoint to the internet.
- **Secrets live in config, not chat.** API keys and tokens go in `.env`/config files with `600` permissions on the machine. Never in prompts, logs, memory files, or repositories. Secret-scan before every push.
- **Supply-chain caution.** Download models from the author's official repo. Random "uncensored" re-uploads can contain anything; a model file is code-adjacent input to your machine. Verify hashes where provided.
- **Corpus hygiene.** Index only what you intend to retrieve. Exclude credentials, private personal data, and anything you would not want quoted back.
- **Backups and rollback.** Back up before production changes; keep a change receipt (what, why, proof, rollback point). One-command restore beats cleverness.
- **Cloud failover is a choice.** If you add free-tier cloud legs, send them the identical grounded payload, know what data leaves, and make the local seat first-class — not an afterthought.
