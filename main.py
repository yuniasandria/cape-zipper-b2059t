#!/usr/bin/env python3
"""Copy picture.jpg next to this script to the output path."""
import os
import shutil
from pathlib import Path

def main():
    src = Path(__file__).resolve().parent / "picture.jpg"
    if not src.is_file():
        raise FileNotFoundError(f"source image missing: {src}")
    if src.stat().st_size == 0:
        raise ValueError(f"source image is empty: {src}")
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)
    print(f"copied {src} -> {out}")

if __name__ == "__main__":
    main()
