# Contributing

Use Python 3.11 or newer. Run `python3 -m unittest discover -s tests -v`, then `python3 build.py` and compare `python3 dist/rewindtrace.pyz examples/demo.jsonl` with examples/demo.txt.

For a new rule, supply a minimal synthetic success, failure and ambiguous case. Explain why the observed fields justify the inference. Preserve line references, include a redaction test and keep the runtime offline. Never attach a raw agent session. Describe expected changes to schema 1 and CLI output. Independent review is required for release. See SECURITY.md for private reporting.

## First change

From a fresh checkout, run the tests with stock Python. Start in `rewindtrace/codex.py` for event parsing or `rewindtrace/analysis.py` for impact rules. Add a regression in `tests/` before changing a rule. For a docs-only change, run each changed example and check it against actual output. Only demo maintainers need Pillow.

Submit a focused pull request describing the decision the report helps a reader make. Include test commands and their results, particularly where the result should remain unknown. [Roadmap](docs/roadmap.md) · [Architecture](docs/architecture.md)
