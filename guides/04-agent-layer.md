# 4. Agent layer

An agent is a model plus tools plus a loop. The safety comes from the harness, not the model.

- **Read-only by default.** Data tools read; they do not write, send, buy, or delete. Add write tools one at a time, each with its own approval.
- **Allowlists.** The agent can only talk to approved users/channels and only call approved tools with approved argument shapes.
- **Kill switch.** One command (and one file flag) stops the agent immediately. Test it.
- **Decision-chain audit.** Log every tool call, input hash, and output so any answer can be replayed and checked.
- **Human decides consequential actions.** The machine prepares, alerts, and sizes; a person approves anything irreversible.
- **Pairing, not passwords in chat.** Tokens go in config files with tight permissions on the machine, never pasted into chat logs.
- **Rate and budget caps.** Cap calls per hour and per day per lane so a loop cannot burn compute or quota overnight.
