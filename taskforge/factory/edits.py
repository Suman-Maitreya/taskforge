"""Applying an LLM's code changes as exact find/replace edits.

Whole-file rewrites of a 4,000-line module are slow and error-prone, so the model
returns edits: a snippet copied from the file and its replacement. Each snippet must
occur exactly once, which makes every edit unambiguous and checkable.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


class EditError(Exception):
    pass


@dataclass
class Edit:
    file: str
    find: str
    replace: str


def parse_edits(raw: list[dict]) -> list[Edit]:
    edits = []
    for e in raw or []:
        if not isinstance(e, dict) or "file" not in e or "replace" not in e:
            raise EditError(f"malformed edit: {str(e)[:120]}")
        edits.append(Edit(str(e["file"]).lstrip("./"), str(e.get("find", "")), str(e["replace"])))
    return edits


def apply_edits(root: Path, edits: list[Edit], allowed_prefixes: tuple[str, ...]) -> dict[str, str]:
    """Return {path: new text} for the changed files (``root`` is not modified)."""
    files: dict[str, str] = {}
    for e in edits:
        if not e.file.startswith(allowed_prefixes) or ".." in e.file:
            raise EditError(f"edit outside the package: {e.file}")
        if e.file not in files:
            path = root / e.file
            files[e.file] = path.read_text(encoding="utf-8") if path.is_file() else None
        text = files[e.file]
        if text is None:
            if e.find:
                raise EditError(f"{e.file} does not exist, so 'find' must be empty")
            files[e.file] = e.replace
            continue
        if not e.find:
            raise EditError(f"empty 'find' for existing file {e.file}")
        count = text.count(e.find)
        if count != 1:
            head = e.find.strip().splitlines()[0][:80] if e.find.strip() else ""
            raise EditError(f"'find' text occurs {count} times in {e.file} (must be exactly once): "
                            f"{head!r}")
        files[e.file] = text.replace(e.find, e.replace, 1)
    return {k: v for k, v in files.items() if v is not None}
