"""Checking a proposed solution against a task, the way a grader would."""
from __future__ import annotations

import json
from pathlib import Path

from .patching import apply_patch, patch_paths
from .runner import run_tests
from .target import Target
from .workspace import workspace


def verify(task_dir: str, target_dir: str, solution_patch: str | None = None) -> dict:
    """Apply starter.patch, then the solution (default: the reference), and run the tests."""
    d = Path(task_dir)
    task = json.loads((d / "task.json").read_text(encoding="utf-8"))
    target = Target.load(target_dir)
    if task["type"] == "write_tests":
        return verify_tests(d, task, target, solution_patch)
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


def _load(target: Target, files: dict[str, str], patch: str) -> dict[str, str]:
    for rel in patch_paths(patch):
        if rel not in files and (target.root / rel).is_file():
            files[rel] = (target.root / rel).read_text(encoding="utf-8")
    return files


def verify_tests(d: Path, task: dict, target: Target, solution_patch: str | None) -> dict:
    """Grade new tests: they must pass on the real code and catch every hidden mutant."""
    starter = (d / task["starter_patch"]).read_text(encoding="utf-8")
    sol_path = Path(solution_patch) if solution_patch else d / task["reference_patch"]
    sol = sol_path.read_text(encoding="utf-8")
    files = apply_patch(_load(target, {}, starter), starter)
    files = apply_patch(_load(target, files, sol), sol)
    changed_code = [p for p in patch_paths(sol) if p == task["file"]]
    with workspace(target.root, files) as ws:
        clean = run_tests(ws, [target.tests])
    failing_on_real_code = sorted(clean.failed())
    caught = []
    src = (target.root / task["file"]).read_text(encoding="utf-8")
    for m in task["mutants"]:
        mutant = apply_patch({task["file"]: src}, (d / m["patch"]).read_text(encoding="utf-8"))
        with workspace(target.root, {**files, **mutant}) as ws:
            caught.append(bool(run_tests(ws, [target.tests]).failed()))
    n = len(task["mutants"])
    resolved = not failing_on_real_code and not changed_code and all(caught)
    return {"task": task["id"], "solution": str(sol_path), "resolved": resolved,
            "mutants_caught": f"{sum(caught)}/{n}",
            "tests_failing_on_real_code": failing_on_real_code,
            "changed_code_under_test": bool(changed_code)}
