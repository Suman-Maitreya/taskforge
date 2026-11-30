"""Throwaway copies of a target codebase that tasks can be applied to."""
from __future__ import annotations

import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator, Mapping

_IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache", ".coverage*", ".git")


@contextmanager
def workspace(src: Path, files: Mapping[str, str] | None = None) -> Iterator[Path]:
    """Copy ``src`` into a temp dir, overwrite ``files`` (relpath -> text), yield the path."""
    tmp = Path(tempfile.mkdtemp(prefix="taskforge-"))
    ws = tmp / "repo"
    try:
        shutil.copytree(src, ws, ignore=_IGNORE)
        for rel, text in (files or {}).items():
            path = ws / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        yield ws
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
