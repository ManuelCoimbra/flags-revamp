#!/usr/bin/env python3
"""Make a copy of the map with few files, for places that limit how many files a page may have.

    python3 bundle.py FOLDER

The map reads hundreds of small files: borders, arms, fonts and pictures for each country, district and municipality. This puts
neighbours of the same kind together in packs/*.json, and writes packs.js, the list of what is where. map-view.js and export.js look
there first, and otherwise fetch the file itself, so dist/ works as it is. Files that are large on their own stay as they are.
"""
import base64
import json
import shutil
import sys
from pathlib import Path

DIST = Path(__file__).parent / "dist"
LARGE, FULL = 150_000, 300_000  # bytes: a file that stays alone, and a pack that takes no more
TEXT = {".js", ".json"}


def group(name):
    """Files of the same group may share a pack: a pack of parishes keeps to its district."""
    folder, file = name.split("/")
    code = file.split(".")[0]
    return folder, code[:5] if code.startswith("PT-") and len(code) == 7 else ""


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    packs, where, alone, now, size = {}, {}, [], None, 0
    names = sorted(p.relative_to(DIST).as_posix() for folder in ("atlas", "arms", "towns", "pictures") for p in (DIST / folder).iterdir())
    names = [n for n in names if n != "atlas/tree.js" and not n.startswith("atlas/names-") and n != "pictures/others.json"]  # the page itself has the first; the last is of the picker
    for name in sorted(names, key=lambda n: (group(n), n)):
        file = DIST / name
        long = file.stat().st_size
        if long >= LARGE:
            alone.append(name)
            continue
        if now is None or group(name) != now[0] or size + long > FULL:
            now, size = (group(name), f"packs/{name.split('.')[0].replace('/', '-')}.json"), 0
            packs[now[1]] = {}
        packs[now[1]][name] = file.read_text("utf-8") if file.suffix in TEXT else base64.b64encode(file.read_bytes()).decode()
        where[name], size = now[1][6:-5], size + long
    shutil.rmtree(out / "packs", ignore_errors=True)
    (out / "packs").mkdir()
    for name, files in packs.items():
        (out / name).write_text("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in files.items()) + "\n}\n", "utf-8")
    lists = {}
    for name, pack in where.items():
        lists.setdefault(pack, []).append(name)
    (out / "packs.js").write_text("// Written by bundle.py: which files are in which of packs/*.json\nself.PACKS = " + json.dumps(lists, separators=(",", ":")).replace('],"', '],\n"') + ";\n", "utf-8")
    print(len(where), "files in", len(packs), "packs,", len(alone), "alone")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
