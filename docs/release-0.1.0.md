# RewindTrace 0.1.0 release checklist

## Local verification

- [x] Run `python3 -m unittest discover -s tests -q` from the project root. All 21 tests passed with Python 3.13 on macOS. The sanitized Codex CLI 0.178.0 capture paired successful and failed command lifecycles. A prefix cut after the second start exercised an incomplete stream. The complete capture needed no parser changes.
- [x] Complete independent code and security review. The reviewer verified the baseline tests and found no runtime network, command execution, restore, referenced-file access, or raw payload emission in the reviewed code. Fixed the missing MIT notice in the portable artifact, trailing dot and space path ambiguity, and an orphan turn-end warning. Re-ran targeted regressions and the full suite. The corrected candidate was verified locally without a second independent review pass.
- [x] Build a wheel using local setuptools and wheel files in disposable environments. Install and run from outside the source tree. Confirm the version, README source commands, stdin JSON, line boundary, and portable invocation. Reproduce both demo files from actual CLI output.
- [x] Inspect the release source file list and unpack both the wheel and portable archive. Review fixture provenance and allowlisted JSONL fields. Scan for common credential formats, absolute personal paths and private infrastructure address patterns. No matches in the checked artifacts. The wheel and portable archive include MIT license text and contain no session fixtures.
- [x] Rebuild `dist/rewindtrace.pyz` twice and confirm byte identity. SHA-256 `1a476a05adef0d0429ed2d8ca18fff62d0045878d33c6a5cd6293a63d77e5861`.
- [x] GitHub and PyPI returned 404 for RewindTrace on December 18, 2026. A focused search found no obvious exact-name software conflict. Recheck PyPI before publishing.

## Before publication

- [ ] Confirm the public name, exact source commit and asset list with the owner. Recheck name availability at release time. Freeze the commit and reproduce its artifact digest.
- [ ] After approval for remote setup, confirm GitHub Actions passes on the Python 3.11–3.14 matrix. Verify the private vulnerability reporting route.
- [ ] Obtain owner approval before pushing, tagging or publishing. Verify public downloads against local hashes after authorized publication.

Real-session verification covers a single ephemeral read-only run with two simple commands. It confirms the command event lifecycle and exit handling on that CLI version. It does not widen the compatibility claim to private rollout data, external tools, or other agent formats.
