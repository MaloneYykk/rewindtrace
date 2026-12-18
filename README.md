# RewindTrace

**See what a workspace restore might leave behind.** RewindTrace turns a saved Codex run into a local report of possible side effects, with evidence lines for each action. Review remote Git changes, package installs, and incomplete commands before deciding what to check next.

![RewindTrace terminal report showing possible persistent effects and unknown outcomes](examples/terminal.svg)

## Quick start

Requires Python 3.11 or later. Run from the source checkout. No runtime packages required.

```sh
python3 -m rewindtrace examples/demo.jsonl
```

The included demo is synthetic. A successful push appears under **may persist**. A failed command and a command without a completion appear under **unknown**. [Full terminal output](examples/demo.txt)

## Review your own run

Pass a saved UTF-8 [Codex exec JSONL export](https://developers.openai.com/codex/noninteractive/) in place of the example file. Keep raw streams private. Use `--since` to start at an inclusive source line or `--json` for a report you can process locally.

```sh
python3 -m rewindtrace examples/demo.jsonl --since 6
python3 -m rewindtrace - --json < examples/demo.jsonl
```

|Result|What to check|
|---|---|
|May persist|Verify possible changes to Git state, installed packages, or external services separately.|
|Workspace candidate|Check whether your restore point includes the reported relative-path patch. F1, F2, and so on identify repeated path strings within a report.|
|Unknown|Investigate missing, failed, or unmodeled actions before retrying.|

Reports omit command text, paths, prompts, and tool payloads. RewindTrace reads the supplied stream without executing its commands. A report cannot establish checkpoint membership, actual service state, or reversibility. Exit 0 means analysis finished. Exit 2 means input or usage error.

## Install or carry a single file

Build an offline portable archive and run it against the fresh sanitized capture.

```sh
python3 build.py
python3 dist/rewindtrace.pyz examples/codex-0.178.0.jsonl
```

Install the source into a virtual environment if you prefer a `rewindtrace` command. The build may download setuptools and wheel.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/rewindtrace --version
```

v0.1 supports Codex exec JSONL. Internal Codex rollout files, App Server messages, and Claude transcripts are outside the supported format. [Architecture and limits](docs/architecture.md) · [Fixture provenance](examples/README.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT license](LICENSE)
