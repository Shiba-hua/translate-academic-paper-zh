"""Small helpers for reading LaTeX projects with input/include files."""

from __future__ import annotations

import re
from pathlib import Path


INPUT_RE = re.compile(r"\\(?:input|include)\s*\{([^}]+)\}")


def uncomment_tex(text: str) -> str:
    """Remove unescaped TeX comments while retaining line boundaries."""
    lines: list[str] = []
    for line in text.splitlines():
        escaped = False
        kept: list[str] = []
        for char in line:
            if char == "%" and not escaped:
                break
            kept.append(char)
            escaped = char == "\\" and not escaped
            if char != "\\":
                escaped = False
        lines.append("".join(kept))
    return "\n".join(lines)


def resolve_input(parent: Path, name: str) -> Path:
    """Resolve an input/include name using LaTeX's usual .tex fallback."""
    candidate = Path(name.strip())
    if not candidate.is_absolute():
        candidate = parent / candidate
    options = [candidate]
    if candidate.suffix == "":
        options.append(candidate.with_suffix(".tex"))
    for option in options:
        if option.is_file():
            return option
    raise FileNotFoundError(f"LaTeX input file not found: {name}")


def expand_inputs(tex_path: Path) -> str:
    """Return a comment-stripped source with input/include files expanded."""
    active: set[Path] = set()
    root = tex_path.parent

    def expand(path: Path) -> str:
        resolved = path.resolve()
        if resolved in active:
            raise ValueError(f"circular LaTeX input detected at: {path}")
        active.add(resolved)
        text = uncomment_tex(path.read_text(encoding="utf-8"))

        def replace(match: re.Match[str]) -> str:
            # LaTeX resolves ordinary project inputs from the main document's
            # working directory, even when the command appears in an included
            # file. Keeping one root also matches the build commands in the
            # skill and lets block-split projects use root-relative inputs.
            child = resolve_input(root, match.group(1))
            return expand(child)

        result = INPUT_RE.sub(replace, text)
        active.remove(resolved)
        return result

    return expand(tex_path)
