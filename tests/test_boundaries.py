import json
import unittest
from rewindtrace import audit, InvalidStream


def check(*items):
    return audit([json.dumps({"type": "item.completed", "item": dict(
        id=str(i), status="completed", **item)}).encode() for i,item in enumerate(items)])


class Boundaries(unittest.TestCase):
    def test_path_aliases(self):
        def patch(path):
            return dict(type="file_change", changes=[dict(path=path, kind="update")])
        r = check(patch("private/key"),patch("private/other"),patch("private/key"))
        self.assertEqual([x["files"] for x in r["timeline"]], [["F1"],["F2"],["F1"]])
        self.assertNotIn("private",json.dumps(r))

    def test_opaque_calls(self):
        report = check(dict(type="mcp_tool_call",server="secret",tool="secret",
                            arguments={"secret":1}, error={"message":"secret"}),
                       dict(type="new_secret_type",secret="secret"))
        self.assertEqual(report["preview"]["unknown"],[1,2])
        self.assertNotIn("secret",json.dumps(report))

    def test_malformed_file(self):
        for value in [[],[None],[{"path":False,"kind":"add"}]]:
            self.assertEqual(check(dict(type="file_change",changes=value))
                             ["preview"]["unknown"],[1])

    def test_limits(self):
        for lines in [[], [b"x"*(2**20+1)], [b"["*2000+b"]"*2000]]:
            with self.assertRaises(InvalidStream):
                audit(lines)

    def test_file_redirection(self):
        report = check(dict(type="command_execution",command="echo secret > secret",exit_code=0))
        self.assertIn("redirection", report["timeline"][0]["inference"])
        self.assertNotIn("secret",json.dumps(report))
