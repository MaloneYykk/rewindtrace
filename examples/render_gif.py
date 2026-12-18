"""Render a real CLI run with paced reveals. Maintainer dependency: Pillow."""
import argparse
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("font", help="path to a monospace TrueType font")
font = ImageFont.truetype(parser.parse_args().font, 17)
args = ["-m", "rewindtrace", "examples/demo.jsonl"]
output = subprocess.check_output([sys.executable, *args], cwd=root, text=True)
lines = ["$ python3 " + " ".join(args), "", *output.splitlines()]
preview = lines.index("Workspace restore preview")
width = int(max(font.getlength(line) for line in lines)) + 40
frames = []
for end in (1, 6, preview, len(lines)):
    frame = Image.new("RGB", (width, len(lines) * 24 + 32), "#101822")
    draw = ImageDraw.Draw(frame)
    for index, line in enumerate(lines[:end]):
        color = "#9ce3c0" if index == 0 else "#f9ca8e" if "may persist" in line else "#dbe5f2"
        draw.text((20, 12 + index * 24), line, font=font, fill=color)
    frames.append(frame)
frames[0].save(root / "examples/terminal.gif", save_all=True, append_images=frames[1:],
               duration=[1000, 1400, 2400, 6500], loop=0)
