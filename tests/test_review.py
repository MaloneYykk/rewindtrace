import unittest
import json
from rewindtrace import audit, InvalidStream


def stream(*events):
    return [json.dumps(r).encode() for r in events]


def edit(path):
    return {"type":"item.completed","item":{"type":"file_change","id":"a",
            "changes":[{"path":path,"kind":"update"}],"status":"completed"}}


class Review(unittest.TestCase):
    def test_windows_normalization_and_partial_turn(self):
        for path in (".git./config", "file "):
            self.assertEqual(audit(stream(edit(path)))["preview"]["unknown"], [1])
        report = audit(stream({"type": "turn.completed"}))
        self.assertEqual(report["warnings"][0]["reason"], "Turn ended without a recorded start")

    def test_unverified(self):
        for path in ["../a",".git/config","/root/a","C:\\demo","a\0b","a/../../b"]:
            self.assertEqual(audit(stream(edit(path)))["preview"]["unknown"],[1])

    def test_clash(self):
        msg={"type":"item.completed","item":{"id":"a","type":"agent_message"}}
        with self.assertRaises(InvalidStream):
            audit(stream(msg,edit("a")))

    def test_turn(self):
        start=edit("a")
        start["type"]="item.started"
        with self.assertRaises(InvalidStream):
            audit(stream(start,{"type":"turn.failed"},{"type":"turn.started"},edit("a")))
