# Fixture provenance

demo.jsonl is fictional. The missing final completion is intentional. No recorded operation needs to be run.

public-48346.jsonl is a sanitized, partial transcription of the three command completions (item_16 through item_18) in the publicly shared Linux reproduction in [openai/codex #48346](https://github.com/openai/codex/issues/48346). Source was the indexed public issue excerpt. This retains event types, ordering, exit codes, completion status, shell wrapper, append operator and the nonempty/empty/nonempty output pattern. Command bodies, paths, output text and identifiers were replaced. No private session data or original executable payload is included. It tests compatibility with a real reported sequence, without independently verifying the original environment or covering a whole session.

codex-0.178.0.jsonl is an owner-authorized fresh capture from Codex CLI 0.178.0 on macOS, in an empty temporary directory with an ephemeral read-only session. The agent ran /usr/bin/true and /usr/bin/false as separate commands. The capture kept thread and turn markers, command lifecycle, allowlisted command names, exit status and replacement item IDs. It dropped other events and discarded all prompts, responses, outputs, and original IDs before writing to disk. No existing session was read. The prefix fixture ends at the second start record. It simulates capture truncation using real source events.

Run `python3 examples/render_terminal.py` from the project root to render the synthetic demo again. Both demo files use actual CLI output.

The GIF reveals the same live command output in four stages. Timing is paced for reading. To regenerate it, use an environment with Pillow and run `python examples/render_gif.py /path/to/monospace.ttf`. The CLI itself requires only Python. For an accessible static transcript, read [demo.txt](demo.txt).
