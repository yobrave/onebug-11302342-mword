import json
import os
import shutil

BOUND = 20

entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
with open(entry_path, encoding="utf-8") as fh:
    word = fh.read().strip()

ok = 1 <= len(word) <= BOUND and " " not in word and "\t" not in word

if ok:
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(outdir, exist_ok=True)
    shutil.copy(entry_path, os.path.join(outdir, "entry.txt"))

print(json.dumps({"word": word, "len": len(word), "within_bound": ok}))
if not ok:
    raise SystemExit(2)
