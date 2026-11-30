"""Running a target's tests and collecting per-test outcomes."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parent.parent


@dataclass
class TestRun:
    outcomes: dict[str, str] = field(default_factory=dict)  # nodeid -> passed/failed/error/skipped
    returncode: int = 0
    output: str = ""
    timed_out: bool = False  # the run was stopped (e.g. a change made a loop never end)

    def passed(self) -> set[str]:
        return {n for n, o in self.outcomes.items() if o == "passed"}

    def failed(self) -> set[str]:
        return {n for n, o in self.outcomes.items() if o in ("failed", "error")}


def _env(extra: dict | None = None) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(
        p for p in [str(_REPO_ROOT), env.get("PYTHONPATH", "")] if p
    )
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env.update(extra or {})
    return env


TIMEOUT_NODE = "<timeout>"


def default_timeout() -> int:
    return int(os.environ.get("TASKFORGE_TEST_TIMEOUT", "120"))


def run_tests(ws: Path, selectors: list[str] | None = None, timeout: int | None = None,
              pythonpath: list[str] | None = None, python: str | None = None) -> TestRun:
    """Run pytest in ``ws`` (optionally only ``selectors``) and return per-test outcomes.

    A run that takes longer than ``timeout`` seconds is stopped. It comes back with
    ``timed_out`` set and a synthetic failed entry, so it never counts as passing.
    ``pythonpath`` lists folders inside ``ws`` (such as ``src``) to import from first."""
    fd, report = tempfile.mkstemp(suffix=".jsonl", prefix="taskforge-report-")
    os.close(fd)
    try:
        cmd = [python or sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
               "-p", "taskforge._pytest_report", *(selectors or [])]
        try:
            env = _env({"TASKFORGE_REPORT": report})
            if pythonpath:
                env["PYTHONPATH"] = os.pathsep.join([str(ws / p) for p in pythonpath]
                                                    + [env["PYTHONPATH"]])
            proc = subprocess.run(cmd, cwd=ws, env=env,
                                  capture_output=True, text=True,
                                  timeout=timeout or default_timeout())
            run = TestRun(returncode=proc.returncode,
                          output=proc.stdout[-4000:] + proc.stderr[-2000:])
        except subprocess.TimeoutExpired:
            run = TestRun(returncode=-1, output="test run timed out", timed_out=True)
        for line in Path(report).read_text(encoding="utf-8").splitlines():
            rec = json.loads(line)
            # Keep the worst outcome if a test reports more than once (call + teardown).
            if run.outcomes.get(rec["nodeid"]) not in ("failed", "error"):
                run.outcomes[rec["nodeid"]] = rec["outcome"]
        if run.timed_out:
            run.outcomes[TIMEOUT_NODE] = "error"
        return run
    finally:
        os.unlink(report)
