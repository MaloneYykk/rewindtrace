# Contributing

Use Python 3.11 or newer. Run `python3 -m unittest discover -s tests -v`, then `python3 build.py` and compare `python3 dist/rewindtrace.pyz examples/demo.jsonl` with examples/demo.txt.

For a new rule, supply a minimal synthetic success, failure and ambiguous case. Explain why the observed fields justify the inference. Preserve line references, include a redaction test and keep the runtime offline. Never attach a raw agent session. Describe expected changes to schema 1 and CLI output. Independent review is required for release. See SECURITY.md for private reporting.
