"""Pack the files of a release: python release.py

Puts them in release/, which git leaves out. The version is the font's own.
"""
import hashlib, re, shutil, zipfile
from pathlib import Path

from fontTools.ttLib import TTFont

HERE = Path(__file__).parent
DIST, OUT = HERE / "dist", HERE / "release"
STYLES = ["FlagsRevamp.ttf", "FlagsRevamp-Bold.ttf", "FlagsRevamp-Italic.ttf", "FlagsRevamp-BoldItalic.ttf"]
EXAMPLE = """<!DOCTYPE html>
<meta charset="utf-8">
<title>Flags Revamp</title>
<link rel="stylesheet" href="web/flags-revamp.css">
<style>body { font: 40px "Flags Revamp", sans-serif }</style>
<p>Hello! 🇬🇹 🇵🇹 😀 👍🏽 <b>Bold</b> <i>Italic</i></p>
"""


def version():
    found = set()
    for name in [*STYLES, "FlagsRevampOnly.ttf"]:
        with TTFont(DIST / name, lazy=True) as font:
            found.add(re.match(r"Version (\d+\.\d+)", font["name"].getDebugName(5))[1])
    assert len(found) == 1, f"the fonts have different versions: {found}"
    major, minor = found.pop().split(".")
    return f"{major}.{minor.rstrip('0') or 0}"


def pack(name, files):
    """Write a zip with a folder of its name. The dates are fixed, so the same files give the same zip."""
    with zipfile.ZipFile(OUT / f"{name}.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        for path, data in files:
            info = zipfile.ZipInfo(f"{name}/{path}", (2026, 1, 1, 0, 0, 0))
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            out.writestr(info, data)


def main():
    number = version()
    notes = (HERE / "release-notes.md").read_text("utf-8")
    names = [f"FlagsRevamp-{number}", f"FlagsRevamp-web-{number}"]
    for name in names:
        assert f"{name}.zip" in notes, f"release-notes.md does not name {name}.zip"
    OUT.mkdir(exist_ok=True)
    install = (HERE / "INSTALL.txt").read_text("utf-8").replace("\n", "\r\n").encode()  # older Notepads need \r\n
    licence = ("OFL.txt", (HERE / "OFL.txt").read_bytes())
    pack(names[0], [*((name, (DIST / name).read_bytes()) for name in STYLES), ("INSTALL.txt", install), licence])
    web = sorted(path for path in (DIST / "web").iterdir() if path.is_file())
    pack(names[1], [("example.html", EXAMPLE.encode()), *((f"web/{path.name}", path.read_bytes()) for path in web)])
    shutil.copy(DIST / "FlagsRevampOnly.ttf", OUT)
    for path in sorted(OUT.iterdir()):
        print(f"{path.stat().st_size / 1e6:6.1f} MB  {hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")


if __name__ == "__main__":
    main()
