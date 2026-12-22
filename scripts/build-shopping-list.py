#!/usr/bin/env python3
"""Pack the shopping-list practice folder so readers can download it in one click."""
from pathlib import Path
import zipfile

FOLDER = Path(__file__).resolve().parents[1] / "examples/shopping-list"
FILES = (".gitignore", "README.txt", "shopping.py", "test_shopping.py")
KITS = {"zh-TW": "shopping-list.zip", "zh-Hans": "shopping-list.zh-Hans.zip", "en": "shopping-list.en.zip"}


def pack(source: Path, target: Path) -> None:
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as kit:
        for name in FILES:
            entry = zipfile.ZipInfo(f"shopping-list/{name}", (2026, 10, 8, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            kit.writestr(entry, (source / name).read_bytes())


if __name__ == "__main__":
    for language, name in KITS.items():
        pack(FOLDER / language, FOLDER / name)
