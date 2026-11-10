"""Scaffold a Lady Gambit classic episode from ep 05 and write its game.pgn.
Usage: python tools/new_classic.py NN slug  (reads PGN text from stdin)"""
import json, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent / "episodes"
nn, slug = sys.argv[1], sys.argv[2]
src = next(ROOT.glob("05-*")); dst = ROOT / f"{nn}-{slug}"
dst.mkdir(exist_ok=False)
for f in ["AGENTS.md", "CLAUDE.md", "hyperframes.json"]:
    shutil.copy(src / f, dst / f)
(dst / "tools").mkdir(); shutil.copy(src / "tools/build.py", dst / "tools/build.py")
name = f"lady-gambit-{nn}-{slug}"
(dst / "meta.json").write_text(json.dumps({"id": name, "name": name, "createdAt": "2026-11-05T10:00:00.000Z"}, indent=2))
pkg = json.loads((src / "package.json").read_text()); pkg["name"] = name
(dst / "package.json").write_text(json.dumps(pkg, indent=2))
(dst / "game.pgn").write_text(sys.stdin.read().strip() + "\n", encoding="utf-8")
print(dst)
