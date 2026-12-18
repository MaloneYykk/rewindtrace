# Evidence model

A local CLI reads one linear stream in physical order. No clock interpolation, session discovery, subprocesses, plugins or network calls. A restore is hypothetical and limited to ordinary workspace files.

1. **Adapter** — codex.py recognizes [events](https://github.com/openai/codex/blob/main/sdk/typescript/src/events.ts) and [items](https://github.com/openai/codex/blob/main/sdk/typescript/src/items.ts). Match by item ID. A completion can stand alone. Duplicate completions, conflicting identities, multiple threads and invalid JSON fail the stream. Message, reasoning and plan items are excluded. Unknown event types generate warnings. Unfinished calls retain their initial position.
2. **Analysis** — analysis.py sorts implicitly by first appearance and uses a fixed output vocabulary. A shell wrapper is tokenized once with shlex. No expansion occurs. The observed field is a transcript claim. The inference field describes possible effects. The first line identifies the action. Aliases use exact path equality within the filtered report. Terminal output shows up to five aliases per patch. Git metadata, absolute and traversal paths are uncertain. No symlink resolution, repository discovery or actual path containment check occurs.
3. **Presentation** — schema 1 contains adapter, since, scope, limitation, warnings, preview and timeline. Each row carries lines, kind, observed, impact, inference and optional files. Preview references are grouped by impact. Warnings apply to the entire input, including before the chosen line.

## Why one adapter

[Codex exec](https://developers.openai.com/codex/noninteractive/) emits explicit item lifecycles. [Codex App Server](https://developers.openai.com/codex/app-server/) uses a separate protocol. [Claude sessions](https://code.claude.com/docs/en/agent-sdk/sessions) and [checkpoint rules](https://code.claude.com/docs/en/checkpointing) need independent evidence about shell edits, forks and links. A future adapter should normalize those facts behind its own parser and reuse the redacted report contract. The prototype's caller attestation has been removed.

## Incomplete evidence

No event proves a mutation. Git push can be up to date. MCP calls may read or write. CLI output can be [missing](https://github.com/openai/codex/issues/48346), and even command events may be [absent](https://github.com/openai/codex/issues/47433). Excerpts can miss the beginning or end of an action. Unsupported shell syntax, aliases, hooks and arbitrary scripts remain outside the classifier. The input must use distinct item IDs. The reporter cannot identify omissions in an otherwise plausible stream.

Input caps are 1 MiB per line, 16 MiB total, 20,000 lines and 250,000 combined opening braces, opening brackets and commas, including those inside strings. This conservative budget limits retained structures. Reports are held until validation completes.
