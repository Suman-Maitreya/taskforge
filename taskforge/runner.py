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


def run_tests(ws: Path, selectors: list[str] | None = None, timeout: int = 300) -> TestRun:
    """Run pytest in ``ws`` (optionally only ``selectors``) and return per-test outcomes."""
    fd, report = tempfile.mkstemp(suffix=".jsonl", prefix="taskforge-report-")
    os.close(fd)
    try:
        cmd = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
               "-p", "taskforge._pytest_report", *(selectors or [])]
        proc = subprocess.run(cmd, cwd=ws, env=_env({"TASKFORGE_REPORT": report}),
                              capture_output=True, text=True, timeout=timeout)
        run = TestRun(returncode=proc.returncode, output=proc.stdout[-4000:] + proc.stderr[-2000:])
        for line in Path(report).read_text(encoding="utf-8").splitlines():
            rec = json.loads(line)
            # Keep the worst outcome if a test reports more than once (call + teardown).
            if run.outcomes.get(rec["nodeid"]) not in ("failed", "error"):
                run.outcomes[rec["nodeid"]] = rec["outcome"]
        return run
    finally:
        os.unlink(report)
