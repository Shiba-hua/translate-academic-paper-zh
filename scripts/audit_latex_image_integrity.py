#!/usr/bin/env python3
"""Verify that two LaTeX manuscripts use the same active image assets."""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

from latex_sources import expand_inputs


INCLUDE_RE = re.compile(
    r"\\includegraphics\s*(\[[^\]]*\])?\s*\{([^}]+)\}", re.DOTALL
)
EXTENSIONS = ("", ".pdf", ".png", ".jpg", ".jpeg", ".eps")


def includes(tex_path: Path) -> list[tuple[str, str]]:
    text = expand_inputs(tex_path)
    return [
        (" ".join((options or "").split()), filename.strip())
        for options, filename in INCLUDE_RE.findall(text)
    ]


def resolve_asset(root: Path, name: str) -> Path | None:
    candidate = Path(name)
    bases = [candidate] if candidate.is_absolute() else [root / candidate]
    for base in bases:
        for extension in EXTENSIONS:
            path = base if extension == "" else base.with_suffix(extension)
            if path.is_file():
                return path
    return None


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare active \\includegraphics calls and asset hashes."
    )
    parser.add_argument("--source-tex", type=Path, required=True)
    parser.add_argument("--translated-tex", type=Path, required=True)
    args = parser.parse_args()

    for tex in (args.source_tex, args.translated_tex):
        if not tex.is_file():
            parser.error(f"LaTeX source not found: {tex}")

    try:
        source = includes(args.source_tex)
        translated = includes(args.translated_tex)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    ok = True
    if source != translated:
        ok = False
        print("FAIL: active \\includegraphics calls differ.")
        width = max(len(source), len(translated))
        for index in range(width):
            left = source[index] if index < len(source) else "<missing>"
            right = translated[index] if index < len(translated) else "<missing>"
            if left != right:
                print(f"  #{index + 1}: source={left}; translated={right}")
    else:
        print(f"PASS: {len(source)} active image calls match in order and options.")

    for _, filename in source:
        original_asset = resolve_asset(args.source_tex.parent, filename)
        translated_asset = resolve_asset(args.translated_tex.parent, filename)
        if original_asset is None or translated_asset is None:
            ok = False
            print(
                f"FAIL: asset missing for {filename}: "
                f"source={original_asset is not None}, translated={translated_asset is not None}"
            )
            continue
        if sha256(original_asset) != sha256(translated_asset):
            ok = False
            print(f"FAIL: SHA-256 differs for {filename}.")
        else:
            print(f"PASS: {filename} hash matches.")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
