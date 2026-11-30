"""Loading a target codebase described by a TARGET.json file."""
from __future__ import annotations

import json
from fnmatch import fnmatch
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Target:
    root: Path
    name: str
    version: str
    package: str
    tests: str
    meta: dict

    @classmethod
    def load(cls, root: str | Path) -> "Target":
        root = Path(root).resolve()
        meta = json.loads((root / "TARGET.json").read_text(encoding="utf-8"))
        return cls(
            root=root,
            name=meta["name"],
            version=meta["version"],
            package=meta["package"],
            tests=meta.get("tests", "tests"),
            meta=meta,
        )

    def source_files(self) -> list[str]:
        """Package source files, relative to the target root, in sorted order."""
        pkg = self.root / self.package
        skip = self.meta.get("exclude", [])
        files = (p.relative_to(self.root).as_posix() for p in pkg.rglob("*.py"))
        # entries may be exact paths or glob patterns such as "pkg/tests/*"
        return sorted(f for f in files if not any(fnmatch(f, pat) for pat in skip))
