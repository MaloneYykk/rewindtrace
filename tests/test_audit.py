import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from rewindtrace import audit, InvalidStream

ROOT = Path(__file__).resolve().parents[1]


def event(cmd, phase="completed", **changes):
    item = dict(id="secret", type="command_execution", command=cmd,
                status="completed", exit_code=0, aggregated_output="secret")
    item.update(changes)
    return {"type": "item." + phase, "item": item}


def run(*rows, since=1):
    return audit([json.dumps(r).encode() for r in rows], since)


class Audit(unittest.TestCase):
    def test_demo(self):
        with (ROOT / "examples/demo.jsonl").open("rb") as f:
            report = audit(f)
        self.assertEqual([a["kind"] for a in report["timeline"]],
                         ["file", "shell", "git", "git", "dependency", "mcp", "git", "shell"])
        self.assertEqual(report["preview"]["may_persist"], [5, 6, 7, 8])
        self.assertEqual(report["preview"]["workspace_candidate"], [3])
        self.assertEqual(report["preview"]["unknown"], [4, 9, 10])

    def test_crossing(self):
        start = event("git push", "started", status="in_progress", exit_code=None)
        report = run(start, event("git push"), since=2)
        self.assertEqual(report["timeline"][0]["lines"], [1, 2])
        self.assertEqual(report["preview"]["unknown"], [1])

    def test_order(self):
        a = event("git push", "started", status="in_progress")
        result = run(a, event("npm ci", id="b"), event("git push"))
        self.assertEqual([r["lines"] for r in result["timeline"]], [[1, 3], [2]])

    def test_only_fixed_strings(self):
        for cmd in ["git push --dry-run", "echo git push", "git push; echo secret",
                    "npm install && false", "$(secret)", "git status", "secret\u001b[31m"]:
            report = run(event(cmd))
            self.assertEqual(report["preview"]["unknown"], [1])
            self.assertNotIn("secret", json.dumps(report))

    def test_shell_wrapper(self):
        report = run(event("/bin/zsh -lc 'git push origin main'"))
        self.assertEqual(report["preview"]["may_persist"], [1])

    def test_partial(self):
        for extra in [dict(exit_code=False), dict(exit_code=2), dict(status="failed"),
                      dict(status=None), dict(exit_code=None)]:
            self.assertEqual(run(event("git push", **extra))["preview"]["unknown"], [1])

    def test_malformed(self):
        for line in [b"invalid", b"[]", b'{"type":"x","type":"y"}', b"\xff",
                     b'{"type":"item.completed"}', b'{"type":"secret","x":NaN}']:
            with self.assertRaises(InvalidStream):
                audit([line])

    def test_ambiguity(self):
        with self.assertRaises(InvalidStream):
            run(event("git push"), event("git push"))
        with self.assertRaises(InvalidStream):
            run(event("git push", "started"), event("npm install"))
        with self.assertRaises(InvalidStream):
            run(event("git push"), since=2)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "leak"
            proc = subprocess.run([sys.executable, "-m", "rewindtrace", "-", "--json"],
                                  cwd=ROOT, input=json.dumps(event(f"touch {target}")),
                                  text=True, capture_output=True, check=True)
            self.assertFalse(target.exists())
            self.assertNotIn(str(target),proc.stdout)
            self.assertEqual(json.loads(proc.stdout)["timeline"][0]["kind"], "shell")

    def test_private_error(self):
        p = subprocess.run([sys.executable, "-m", "rewindtrace", "-"], cwd=ROOT,
                           input="secret", text=True, capture_output=True)
        self.assertEqual(p.returncode, 2)
        self.assertNotIn("secret", p.stderr)
        self.assertFalse(p.stdout)
