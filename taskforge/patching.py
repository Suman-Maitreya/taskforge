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
        if rel not in out and lines[i].startswith("--- /dev/null"):
            out[rel] = ""          # a patch that creates a new file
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
            old_left = int(m.group(2)) if m.group(2) is not None else 1
            new_left = int(m.group(4)) if m.group(4) is not None else 1
            i += 1
            # consume exactly the hunk's lines, so a following "--- a/next_file" header is
            # never mistaken for a removed line
            while i < len(lines) and (old_left or new_left or lines[i].startswith("\\")):
                tag, body = lines[i][:1], lines[i][1:]
                if tag == "\n":            # some editors strip the space on blank context lines
                    tag, body = " ", "\n"
                if tag == "\\":
                    if result and result[-1].endswith("\n"):
                        result[-1] = result[-1][:-1]
                elif tag in (" ", "-"):
                    old_left -= 1
                    new_left -= tag == " "
                    if pos >= len(src) or src[pos].rstrip("\n") != body.rstrip("\n"):
                        raise PatchError(f"{rel}: context mismatch at line {pos + 1}")
                    if tag == " ":
                        result.append(src[pos])
                    pos += 1
                elif tag == "+":
                    new_left -= 1
                    result.append(body)
                else:
                    raise PatchError(f"{rel}: unexpected line in hunk: {lines[i]!r}")
                i += 1
        result.extend(src[pos:])
        out[rel] = "".join(result)
    return out


def patch_paths(patch: str) -> list[str]:
    """Files a unified diff changes or creates, in order."""
    lines = patch.splitlines()
    paths = []
    for a, b in zip(lines, lines[1:]):
        if a.startswith("--- ") and b.startswith("+++ "):
            rel = b[4:].strip()
            paths.append(rel[2:] if rel.startswith("b/") else rel)
    return paths
