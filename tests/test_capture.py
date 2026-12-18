from pathlib import Path
import unittest
from rewindtrace import audit


class PublicCapture(unittest.TestCase):
    def test_fresh_codex_capture_and_interrupted_prefix(self):
        examples = Path(__file__).resolve().parents[1] / "examples"
        full = (examples / "codex-0.178.0.jsonl").read_bytes().splitlines()
        prefix = (examples / "codex-0.178.0-prefix.jsonl").read_bytes().splitlines()
        self.assertEqual(prefix, full[:5])
        report = audit(full)
        self.assertEqual(report["warnings"], [])
        self.assertEqual([row["lines"] for row in report["timeline"]], [[3, 4], [5, 6]])
        self.assertEqual([row["observed"] for row in report["timeline"]],
                         ["Command exit 0", "Command exit 1 (failed)"])
        report = audit(prefix)
        self.assertEqual(report["timeline"][-1]["observed"], "No completion")
        self.assertEqual(report["warnings"][0]["line"], 5)
        self.assertEqual(report["preview"]["unknown"], [3, 5])

    def test_missing_output_does_not_clear_risk(self):
        path = Path(__file__).resolve().parents[1]/"examples/public-48346.jsonl"
        with path.open("rb") as source:
            report = audit(source)
        self.assertEqual(report["preview"]["unknown"], [1,2,3])
        self.assertEqual([r["observed"] for r in report["timeline"]], ["Command exit 0"]*3)
