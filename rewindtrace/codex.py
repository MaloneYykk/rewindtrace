"""Codex exec JSONL adapter. Preserve physical line numbers and action lifetimes."""
import json
from dataclasses import dataclass, field

MAX_LINE = 2**20
MAX_STREAM = 16 * MAX_LINE
MAX_EVENTS = 20_000


class InvalidStream(ValueError):
    """Messages must never contain input values."""


@dataclass
class Action:
    item: dict
    lines: list[int]
    complete: bool = False


@dataclass
class Stream:
    actions: list[Action] = field(default_factory=list)
    warnings: list[dict] = field(default_factory=list)
    last: int = 0

    def warn(self, line, reason):
        self.warnings.append({"line": line, "reason": reason})


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError
        result[key] = value
    return result


def reject(_):
    raise ValueError


def records(source):
    if hasattr(source, "readline"):
        yield from iter(lambda: source.readline(MAX_LINE + 1), b"")
    else:
        yield from source


def parse(source):
    stream = Stream()
    active = {}
    seen = set()
    size = 0
    structure = 0
    known = False
    in_turn = False
    for line, data in enumerate(records(source), 1):
        size += len(data)
        structure += data.count(b"{") + data.count(b"[") + data.count(b",")
        stream.last = line
        if size > MAX_STREAM or len(data) > MAX_LINE or line > MAX_EVENTS or structure > 250_000:
            raise InvalidStream(f"Input limit exceeded at L{line}")
        try:
            record = json.loads(data.decode("utf-8"), object_pairs_hook=unique,
                                parse_constant=reject)
            event = record["type"]
            if not isinstance(event, str):
                raise ValueError
            if event == "thread.started":
                if line != 1:
                    raise ValueError
            elif event == "turn.started":
                if in_turn or active:
                    raise ValueError
                in_turn = True
            elif event in ("turn.completed", "turn.failed", "error"):
                if event != "error":
                    if not in_turn:
                        stream.warn(line, "Turn ended without a recorded start")
                    in_turn = False
                    if active:
                        stream.warn(line, "Outstanding items at turn end")
                        seen.update(active)
                        active.clear()
                if event != "turn.completed":
                    stream.warn(line, "Agent reported an error or failed turn")
            elif event in ("item.started", "item.updated", "item.completed"):
                item = record["item"]
                key, kind = item["id"], item["type"]
                if not all(isinstance(x, str) and x.strip() for x in (key, kind)):
                    raise ValueError
                if key in seen:
                    raise ValueError
                if kind == "command_execution" and not isinstance(item.get("command"), str):
                    raise ValueError
                action = active.get(key)
                if action:
                    if event == "item.started" or any(
                        action.item.get(k) != item.get(k)
                        for k in ("type", "command", "tool", "server")
                    ):
                        raise ValueError
                    action.item = item
                    action.lines.append(line)
                else:
                    action = Action(item, [line])
                    if kind not in ("agent_message", "reasoning", "todo_list"):
                        stream.actions.append(action)
                    active[key] = action
                if event == "item.completed":
                    action.complete = True
                    seen.add(key)
                    del active[key]
            else:
                stream.warn(line, "Unsupported event omitted")
                continue
            known = True
        except (ValueError, TypeError, KeyError, RecursionError):
            raise InvalidStream(f"Invalid or conflicting event at L{line}") from None
    if not known:
        raise InvalidStream("Expected one Codex exec JSONL stream")
    if active or in_turn:
        stream.warn(stream.last, "Unfinished turn or activity")
    return stream
