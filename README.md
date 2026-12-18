# RewindTrace

**See what a workspace restore might leave behind.** RewindTrace turns a saved Codex run into a local report of possible side effects, with evidence lines for each action. Review remote Git changes, package installs, and incomplete commands before deciding what to check next.

![RewindTrace terminal report showing possible persistent effects and unknown outcomes](https://raw.githubusercontent.com/MaloneYykk/rewindtrace/v0.1.1/examples/terminal.gif)

## Quick start

Install the [PyPI release](https://pypi.org/project/rewindtrace/0.1.1/) with Python 3.11 or later. On macOS or Linux:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install rewindtrace==0.1.1
.venv/bin/rewindtrace --version
```

To review a saved Codex exec export, run `.venv/bin/rewindtrace run.jsonl`, replacing `run.jsonl` with your file.

### Try the included demo

To try RewindTrace on synthetic data, run the example from the release checkout.

```sh
git clone --depth 1 --branch v0.1.1 https://github.com/MaloneYykk/rewindtrace.git
cd rewindtrace
python3 -m rewindtrace examples/demo.jsonl
```

The included demo is synthetic. A successful push appears under **may persist**. A failed command and a command without a completion appear under **unknown**. [Full terminal output](https://github.com/MaloneYykk/rewindtrace/blob/v0.1.1/examples/demo.txt)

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

Download `rewindtrace.pyz` from the [v0.1.1 release](https://github.com/MaloneYykk/rewindtrace/releases/tag/v0.1.1). Run it directly with Python. For example, from the download directory:

```sh
python3 rewindtrace.pyz --version
```

For a shell command, download the wheel from the same release. On macOS or Linux:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index ./rewindtrace-0.1.1-py3-none-any.whl
.venv/bin/rewindtrace --version
```

Use your saved export as the positional argument. For example, `rewindtrace run.jsonl --since 6` starts the review at source line 6. To build the portable archive offline from a checkout, run `python3 build.py`.

v0.1 supports Codex exec JSONL. Internal Codex rollout files, App Server messages, and Claude transcripts are outside the supported format. [Architecture and limits](https://github.com/MaloneYykk/rewindtrace/blob/v0.1.1/docs/architecture.md) · [Fixture provenance](https://github.com/MaloneYykk/rewindtrace/blob/v0.1.1/examples/README.md) · [Contributing](https://github.com/MaloneYykk/rewindtrace/blob/v0.1.1/CONTRIBUTING.md) · [Security](https://github.com/MaloneYykk/rewindtrace/blob/v0.1.1/SECURITY.md) · [MIT license](https://github.com/MaloneYykk/rewindtrace/blob/v0.1.1/LICENSE) · [Roadmap](https://github.com/MaloneYykk/rewindtrace/blob/v0.1.1/docs/roadmap.md)
