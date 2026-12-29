#!/usr/bin/env python3
"""Package the handbook as an installable skill.

Writes dist/product-engineering.zip holding SKILL.md and the wiki pages under a
product-engineering/ folder: the file to upload in Claude's skill settings.
"""
import sys
import zipfile
from pathlib import Path

from check import wiki_pages

ROOT = Path(__file__).resolve().parent.parent
NAME = "product-engineering"
OUT = ROOT / "dist" / f"{NAME}.zip"


def main() -> int:
    files = [ROOT / "SKILL.md"] + wiki_pages()
    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, f"{NAME}/{path.relative_to(ROOT)}")
    print(f"{OUT.relative_to(ROOT)}: {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
