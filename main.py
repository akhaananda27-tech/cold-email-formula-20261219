# SPDX-License-Identifier: MIT
import os
from pathlib import Path

def main():
    # Read the entry beside this script, wherever the caller runs from.
    here = Path(__file__).resolve().parent
    text = (here / "line.txt").read_text(encoding="utf-8").strip()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out_dir) / "entry.txt" if out_dir else Path.cwd() / "output" / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
