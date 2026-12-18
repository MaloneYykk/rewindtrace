"""Only controlled labels, integers and source references leave this module."""
import re
import shlex

UNKNOWN = "unknown"
PERSIST = "may_persist"
LOCAL = "workspace_candidate"
SCOPE = "Ordinary workspace files only. Git metadata, remote systems and caches excluded."
LIMIT = "Events can be missing or misleading. No operation is certified safe or reversible."


def shell(command):
    """Recognize a narrow, single-command grammar. Never expand shell input."""
    unknown = ("shell", UNKNOWN, "Unmodeled command or filesystem effects")
    if len(command) > 8192 or any(x in command for x in "\r\n\x00"):
        return unknown
    try:
        words = shlex.split(command)
        if (len(words) == 3 and words[0].split("/")[-1] in ("bash", "sh", "zsh")
                and words[1] in ("-c", "-lc")):
            command = words[2]
            words = shlex.split(command)
    except ValueError:
        return unknown
    if ">" in command:
        return "shell", UNKNOWN, "Possible output redirection, verify target"
    if not words or re.search(r"[;&|$()\x60<>\\]", command):
        return unknown
    if words[0] == "git":
        verb = words[1] if len(words) > 1 else ""
        if any(x in ("-n", "--dry-run", "--help", "-h") for x in words):
            return "git", UNKNOWN, "Git options prevent reliable effect inference"
        if verb == "push":
            return "git", PERSIST, "Push may have updated remote refs"
        if verb in ("commit", "merge", "rebase", "tag", "reset", "fetch", "pull", "stash"):
            return "git", PERSIST, "Git history, refs or index may have changed"
        return "git", UNKNOWN, "Git operation lacks a modeled effect"
    if words[:3] in (["python", "-m", "pip"], ["python3", "-m", "pip"]):
        words = words[2:]
    if (words[0] in ("npm", "pnpm", "yarn", "pip", "pip3", "uv", "bun")
            and words[1:2] and words[1] in
            ("install", "add", "remove", "uninstall", "ci", "sync", "update")):
        return "dependency", PERSIST, "Installed packages, scripts or caches may persist"
    return unknown


def relative(path):
    return (not any(c in path for c in ("\x00", "\\", ":"))
            and all(part and not part.endswith((".", " ")) and part.lower() != ".git"
                    for part in path.split("/")))


def describe(action):
    item = action.item
    kind = item["type"]
    status = item.get("status")
    fact = "Completion recorded"
    impact = UNKNOWN
    reason = "Unrecognized item"
    category = "other"
    if kind == "command_execution":
        category, impact, reason = shell(item["command"])
        code = item.get("exit_code")
        if type(code) is int and -255 <= code <= 255:
            fact = f"Command exit {code}"
        else:
            fact = "Command exit unknown"
        if status != "completed" or type(code) is not int or code != 0:
            impact, reason = UNKNOWN, "Command unsuccessful or uncertain, partial effects possible"
    elif kind == "file_change":
        category = "file"
        changes = item.get("changes")
        if (isinstance(changes, list) and changes and status == "completed"
            and all(isinstance(c, dict) and isinstance(c.get("path"), str)
                    and c["path"].strip() and c.get("kind") in ("add", "update", "delete")
                    for c in changes)):
            counts = [sum(c["kind"] == k for c in changes) for k in ("add", "update", "delete")]
            fact = "Patch reported (+{} ~{} -{})".format(*counts)
            impact, reason = LOCAL, "Check path inclusion and later edits before restoring"
            if not all(relative(c["path"]) for c in changes):
                impact, reason = UNKNOWN, "Path may be outside ordinary workspace files"
        else:
            fact, reason = "Patch unconfirmed", "Incomplete or failed patch"
    elif kind in ("mcp_tool_call", "tool_call", "web_search", "collab_tool_call"):
        category = {"mcp_tool_call":"mcp", "web_search":"web"}.get(kind, "tool")
        if kind == "mcp_tool_call" and status == "completed" and not item.get("error") and (
            isinstance(item.get("result"), dict) and
            all(isinstance(item.get(k), str) and item[k].strip() for k in ("server","tool"))
        ):
            fact = "MCP completion reported"
            impact, reason = PERSIST, "External state or disclosure possible, verify with provider"
        else:
            fact, reason = "Tool event recorded", "Tool effects unverified"
    if not action.complete:
        fact, impact, reason = "No completion", UNKNOWN, "Partial effects possible"
    elif status == "failed":
        fact += " (failed)"
    return category, fact, impact, reason


def summarize(stream, since):
    timeline = []
    aliases = {}
    preview = {PERSIST: [], LOCAL: [], UNKNOWN: []}
    for action in stream.actions:
        first = action.lines[0]
        if action.complete and action.lines[-1] < since:
            continue
        kind, fact, impact, reason = describe(action)
        if first < since:
            impact, reason = UNKNOWN, "Action crosses the selected boundary"
        timeline.append(dict(lines=action.lines, kind=kind, observed=fact,
                             impact=impact, inference=reason))
        if kind == "file" and fact.startswith("Patch reported"):
            timeline[-1]["files"] = [
                aliases.setdefault(c["path"], f"F{len(aliases)+1}")
                for c in action.item["changes"]]
        preview[impact].append(first)
    return dict(schema=1, adapter="codex-exec", since=since, scope=SCOPE, limitation=LIMIT,
                warnings=stream.warnings, preview=preview, timeline=timeline)
