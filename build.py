"""Build a standalone, dependency-free Python zip application."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo

root = Path(__file__).parent
target = root / "dist" / "rewindtrace.pyz"
target.parent.mkdir(exist_ok=True)
with ZipFile(target, "w") as z:
    z.writestr(ZipInfo("LICENSE"), (root / "LICENSE").read_bytes())
    z.writestr(ZipInfo("__main__.py"), "from rewindtrace.__main__ import main\nmain()\n")
    for path in sorted((root / "rewindtrace").glob("*.py")):
        z.writestr(ZipInfo("rewindtrace/" + path.name), path.read_bytes())
print(target.name)
