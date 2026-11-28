"""Checking a proposed solution against a task, the way a grader would."""
from __future__ import annotations

import json
from pathlib import Path

from .patching import apply_patch
from .runner import run_tests
from .target import Target
from .workspace import workspace


def verify(task_dir: str, target_dir: str, solution_patch: str | None = None) -> dict:
    """Apply starter.patch, then the solution (default: the reference), and run the tests."""
    d = Path(task_dir)
    task = json.loads((d / "task.json").read_text(encoding="utf-8"))
    target = Target.load(target_dir)
    rel = task["file"]
    files = {rel: (target.root / rel).read_text(encoding="utf-8")}
    files = apply_patch(files, (d / task["starter_patch"]).read_text(encoding="utf-8"))
    sol = Path(solution_patch) if solution_patch else d / task["reference_patch"]
    files = apply_patch(files, sol.read_text(encoding="utf-8"))
    with workspace(target.root, files) as ws:
        run = run_tests(ws, [target.tests])
    f2p = task["FAIL_TO_PASS"]
    f2p_ok = [t for t in f2p if run.outcomes.get(t) == "passed"]
    others_failed = sorted(run.failed() - set(f2p))
    resolved = len(f2p_ok) == len(f2p) and not others_failed
    return {"task": task["id"], "solution": str(sol), "resolved": resolved,
            "fail_to_pass_passed": f"{len(f2p_ok)}/{len(f2p)}",
            "other_tests_failed": others_failed}
