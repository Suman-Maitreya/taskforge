"""Hash manifests that prove two runs produced identical tasks."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

EXCLUDE = {"manifest.json", "run_log.json", "report.html"}  # report is derived from the rest


def build_manifest(out_dir: Path) -> dict:
    files = {}
    for p in sorted(out_dir.rglob("*")):
        if p.is_file() and p.name not in EXCLUDE:
            data = p.read_bytes().replace(b"\r\n", b"\n")
            files[p.relative_to(out_dir).as_posix()] = hashlib.sha256(data).hexdigest()
    digest = hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()
    return {"digest": digest, "files": files}


def write_manifest(out_dir: Path) -> dict:
    man = build_manifest(out_dir)
    (out_dir / "manifest.json").write_text(json.dumps(man, indent=1), encoding="utf-8")
    return man
