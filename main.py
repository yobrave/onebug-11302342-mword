import json
import os
from pathlib import Path

if __name__ == "__main__":
    STAMP = "r422mword"
    here = Path(__file__).resolve().parent
    land = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    gate = Path(land)
    gate.mkdir(parents=True, exist_ok=True)
    word = (here / "entry.txt").read_text(encoding="utf-8")
    (gate / "entry.txt").write_text(word, encoding="utf-8")
    slim = word.strip()
    ok = 1 <= len(slim) <= 20 and slim != ""
    print(json.dumps({"ok": ok, "word_chars": len(slim), "stage": "naming-desk", "stamp": STAMP}))
