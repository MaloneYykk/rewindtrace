"""Command line interface for RewindTrace."""
import argparse
import json
import os
import stat
import sys

from . import InvalidStream, __version__, audit


def human(report):
    print(f"RewindTrace {__version__}  |  Codex exec  |  from L{report['since']}")
    print(report["scope"])
    for note in report["warnings"]:
        print(f"! L{note['line']}  {note['reason']}")
    print("\nEvidence       Activity     Reported fact")
    for row in report["timeline"]:
        lines = row["lines"]
        evidence = f"L{lines[0]}"
        if len(lines) > 1:
            evidence += f" / L{lines[-1]}"
        files = " ".join(row.get("files", [])[:5])
        print(f"{evidence:<15}{row['kind']:<13}{row['observed']} {files}".rstrip())
        print(f"  {row['impact'].replace('_',' ')}: {row['inference']}")
    print("\nWorkspace restore preview")
    for key, refs in report["preview"].items():
        print(f"  {key.replace('_',' '):21}" +
              (", ".join(f"L{x}" for x in refs) or "—"))
    print(report["limitation"])


def read_file(path, since):
    if path == "-":
        return audit(sys.stdin.buffer, since)
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_NONBLOCK", 0)
                 | getattr(os, "O_NOFOLLOW", 0))
    with os.fdopen(fd, "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise InvalidStream("Expected a regular file or stdin")
        return audit(stream, since)


def main():
    parser = argparse.ArgumentParser(
        prog="rewindtrace", description="Review what a workspace restore may leave behind.",
        epilog="Example: rewindtrace examples/demo.jsonl --since 5 --json")
    parser.add_argument("stream", help="Codex exec JSONL file, or - for stdin")
    parser.add_argument("--since", type=int, default=1, metavar="LINE",
                        help="include actions from this 1-based line (default 1)")
    parser.add_argument("--json", action="store_true", help="emit schema 1 JSON")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args()
    try:
        report = read_file(args.stream, args.since)
    except InvalidStream as exc:
        parser.error(str(exc))
    except (OSError, ValueError):
        parser.error("Cannot read input")
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        human(report)


if __name__ == "__main__":
    main()
