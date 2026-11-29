"""Writing a validated task to disk."""
from __future__ import annotations

import json
from pathlib import Path

from .candidates import Candidate
from .target import Target
from .validate import Verdict


def task_id(target: Target, cand: Candidate, keep_docstring: bool) -> str:
    suffix = "" if keep_docstring else "-nodoc"
    return f"{target.name}__{cand.id_slug}{suffix}".replace("/", "_")


def bug_task_id(target: Target, cand: Candidate) -> str:
    return f"{target.name}__fixbug__{cand.id_slug}".replace("/", "_")


def write_task(out_dir: Path, tid: str, target: Target, cand: Candidate, verdict: Verdict,
               requirement: str, starter_patch: str, reference_patch: str,
               level: str, keep_docstring: bool, seed: int,
               requirement_info: dict | None = None, task_type: str = "implement_feature",
               extra: dict | None = None) -> Path:
    d = out_dir / "tasks" / tid
    d.mkdir(parents=True, exist_ok=True)
    task = {
        "id": tid,
        "type": task_type,
        "difficulty": level,
        "docstring_given": bool(keep_docstring and cand.docstring),
        "target": {"name": target.name, "version": target.version,
                   "sdist_sha256": target.meta.get("sdist_sha256")},
        "file": cand.file,
        "symbol": cand.qualname,
        "symbol_kind": cand.kind,
        "lines_removed": cand.body_lines,
        "requirement_file": "requirement.md",
        "requirement_source": (requirement_info or {}).get("requirement_source", "template"),
        "requirement_leak_check": (requirement_info or {}).get("leak_check"),
        "starter_patch": "starter.patch",
        "reference_patch": "reference.patch",
        "FAIL_TO_PASS": verdict.fail_to_pass,
        "PASS_TO_PASS_count": verdict.pass_to_pass_count,
        "validation": {
            "starter_runs": verdict.starter_runs,
            "starter_failures_each_run": verdict.starter_fails,
            "reference_runs": verdict.reference_runs,
            "reference_passes": verdict.reference_passes,
            "collateral_failures": len(verdict.collateral),
        },
        "seed": seed,
    }
    if extra:
        task.update(extra)
    (d / "task.json").write_text(json.dumps(task, indent=2) + "\n", encoding="utf-8")
    (d / "requirement.md").write_text(requirement, encoding="utf-8")
    (d / "starter.patch").write_text(starter_patch, encoding="utf-8")
    (d / "reference.patch").write_text(reference_patch, encoding="utf-8")
    return d
