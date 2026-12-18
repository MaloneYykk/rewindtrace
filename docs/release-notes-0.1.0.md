# RewindTrace v0.1.0

Review what might persist after restoring ordinary workspace files. RewindTrace reads Codex exec JSONL and produces a local, line-linked report of workspace candidates, possible persistent effects, and unknown outcomes.

- Text and JSON reports from a file or stdin, with an optional starting line.
- Possible Git, dependency, and external-tool effects identified with conservative rules.
- Command text, raw paths, prompts, and tool payloads omitted from reports.

Requires Python 3.11 or newer. Run `python3 -m rewindtrace examples/demo.jsonl` from the source checkout or use the portable archive. See the README for installation and the recorded terminal demo.

The first release supports Codex exec JSONL. RewindTrace cannot determine checkpoint membership, confirm external state, or perform a restore.
