#!/usr/bin/env python3
"""Compare active LaTeX table layout structure between two manuscripts."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from latex_sources import expand_inputs


TABLE_RE = re.compile(
    r"\\begin\{(?P<kind>table\*?)\}(?P<float>\[[^\]]*\])?"
    r"(?P<body>.*?)\\end\{(?P=kind)\}",
    re.DOTALL,
)
TABULAR_RE = re.compile(r"\\begin\{(?P<kind>tabular\*?|tabularx|longtable)\}")
ADJUSTBOX_RE = re.compile(r"\\begin\{adjustbox\}\{(?P<options>[^}]*)\}")


@dataclass(frozen=True)
class TableLayout:
    kind: str
    float_options: str
    centered: bool
    tabular_kind: str
    columns: str
    adjustbox_options: str


def normalize(value: str | None) -> str:
    return " ".join((value or "").split())


def read_braced(text: str, start: int) -> tuple[str, int] | None:
    while start < len(text) and text[start].isspace():
        start += 1
    if start >= len(text) or text[start] != "{":
        return None
    depth = 0
    for index in range(start, len(text)):
        if text[index] == "{":
            depth += 1
        elif text[index] == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1 : index], index + 1
    return None


def tabular_layout(body: str) -> tuple[str, str]:
    match = TABULAR_RE.search(body)
    if not match:
        return "<missing>", "<missing>"
    kind = match.group("kind")
    first = read_braced(body, match.end())
    if first is None:
        return kind, "<missing>"
    if kind in {"tabular*", "tabularx"}:
        second = read_braced(body, first[1])
        return kind, normalize(second[0]) if second else "<missing>"
    return kind, normalize(first[0])


def layouts(path: Path) -> list[TableLayout]:
    text = expand_inputs(path)
    result: list[TableLayout] = []
    for match in TABLE_RE.finditer(text):
        body = match.group("body")
        tabular_kind, columns = tabular_layout(body)
        adjustbox = ADJUSTBOX_RE.search(body)
        result.append(
            TableLayout(
                kind=match.group("kind"),
                float_options=normalize(match.group("float")),
                centered=bool(re.search(r"\\centering\b", body)),
                tabular_kind=tabular_kind,
                columns=columns,
                adjustbox_options=(
                    normalize(adjustbox.group("options")) if adjustbox else ""
                ),
            )
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare table floats, centering, column specs, and adjustbox options."
    )
    parser.add_argument("--source-tex", type=Path, required=True)
    parser.add_argument("--translated-tex", type=Path, required=True)
    args = parser.parse_args()

    for path in (args.source_tex, args.translated_tex):
        if not path.is_file():
            parser.error(f"LaTeX source not found: {path}")

    try:
        source = layouts(args.source_tex)
        translated = layouts(args.translated_tex)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    ok = source == translated

    if ok:
        print(f"PASS: {len(source)} active table layouts match structurally.")
        return 0

    print(
        "FAIL: table layout structures differ "
        f"(source={len(source)}, translated={len(translated)})."
    )
    for index in range(max(len(source), len(translated))):
        left = source[index] if index < len(source) else "<missing>"
        right = translated[index] if index < len(translated) else "<missing>"
        if left != right:
            print(f"  #{index + 1}: source={left}")
            print(f"       translated={right}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
