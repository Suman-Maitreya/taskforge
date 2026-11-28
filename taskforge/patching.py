"""Making and applying unified diffs without external tools."""
from __future__ import annotations

import difflib
import re

_HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def make_patch(rel: str, before: str, after: str) -> str:
    diff = difflib.unified_diff(
        before.splitlines(keepends=True), after.splitlines(keepends=True),
        fromfile=f"a/{rel}", tofile=f"b/{rel}", n=3,
    )
    return "".join(d if d.endswith("\n") else d + "\n\\ No newline at end of file\n" for d in diff)


class PatchError(Exception):
    pass


def apply_patch(files: dict[str, str], patch: str) -> dict[str, str]:
    """Apply a unified diff to ``files`` (relpath -> text) and return the changed files."""
    out = dict(files)
    lines = patch.splitlines(keepends=True)
    i = 0
    while i < len(lines):
        if not lines[i].startswith("--- "):
            i += 1
            continue
        rel = lines[i + 1][4:].strip()
        rel = rel[2:] if rel.startswith("b/") else rel
        if rel not in out:
            raise PatchError(f"file not found: {rel}")
        src = out[rel].splitlines(keepends=True)
        result: list[str] = []
        pos = 0
        i += 2
        while i < len(lines) and lines[i].startswith("@@"):
            m = _HUNK.match(lines[i])
            if not m:
                raise PatchError(f"bad hunk header: {lines[i]!r}")
            start = int(m.group(1)) - (0 if m.group(2) == "0" else 1)
            result.extend(src[pos:start])
            pos = start
            i += 1
            while i < len(lines) and lines[i][:1] in (" ", "-", "+", "\\"):
                tag, body = lines[i][:1], lines[i][1:]
                if tag == "\\":
                    if result and result[-1].endswith("\n"):
                        result[-1] = result[-1][:-1]
                elif tag in (" ", "-"):
                    if pos >= len(src) or src[pos].rstrip("\n") != body.rstrip("\n"):
                        raise PatchError(f"{rel}: context mismatch at line {pos + 1}")
                    if tag == " ":
                        result.append(src[pos])
                    pos += 1
                else:
                    result.append(body)
                i += 1
        result.extend(src[pos:])
        out[rel] = "".join(result)
    return out
