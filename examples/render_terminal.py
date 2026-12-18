"""Render actual local CLI output as a GitHub-friendly terminal card."""
import html
from pathlib import Path
import subprocess
import sys


root = Path(__file__).resolve().parents[1]
command = ["-m", "rewindtrace", "examples/demo.jsonl"]
output = subprocess.check_output([sys.executable, *command], cwd=root, text=True)
(root / "examples/demo.txt").write_text(output, encoding="utf-8")
lines = ["$ python3 " + " ".join(command), "", *output.splitlines()]
height = 80 + 21 * len(lines)
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" role="img" aria-label="RewindTrace terminal demonstration">',
    f'<rect width="1000" height="{height}" rx="14" fill="#101822"/>',
    '<circle cx="24" cy="23" r="5" fill="#ef827f"/>',
    '<circle cx="42" cy="23" r="5" fill="#edc278"/>',
    '<circle cx="60" cy="23" r="5" fill="#82c9a4"/>',
    '<g font-family="ui-monospace, Menlo, monospace" font-size="15" xml:space="preserve">',
]
for index, line in enumerate(lines):
    color = "#9ce3c0" if index == 0 else "#f9ca8e" if "may persist" in line else "#dbe5f2"
    svg.append(f'<text x="24" y="{64 + 21*index}" fill="{color}">{html.escape(line)}</text>')
svg.append("</g></svg>")
(root / "examples/terminal.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
