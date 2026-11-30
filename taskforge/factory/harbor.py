"""Writing Harbor 0.25 task packages and running Harbor's nop and oracle checks.

Layout of one task (what Harbor expects):

    <task>/instruction.md          what the agent is asked to do (the only file it sees)
    <task>/task.toml               metadata: repository, base_commit, licence, timeouts
    <task>/environment/Dockerfile  the repository at base_commit with its dependencies
    <task>/solution/solve.sh       applies solution.patch (used by the oracle agent)
    <task>/tests/test.sh           runs the suite + new tests and writes the reward
    <task>/tests/fail_to_pass.json, pass_to_pass.json, test_feature.py, grade.py, tf_report.py
"""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from ..patching import make_patch
from .generate import TEST_PATH, FeatureSpec
from .repo import RepoSpec

_TF_REPORT = '''"""Pytest plugin: one JSON line per test with its node id and outcome."""
import json
import os


def pytest_runtest_logreport(report):
    path = os.environ.get("TF_REPORT")
    if not path:
        return
    if report.when == "call" or (report.when in ("setup", "teardown") and report.outcome != "passed"):
        outcome = report.outcome if (report.when == "call" or report.skipped) else "error"
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"nodeid": report.nodeid, "outcome": outcome}) + "\\n")
'''

_GRADE = '''"""Turn per-test outcomes into a Harbor reward.

reward = 0.0 if any pass_to_pass test did not pass; otherwise the share of
fail_to_pass tests that passed (1.0 when all of them pass).
"""
import json
import sys
from pathlib import Path

results, tests_dir, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
f2p = json.loads((tests_dir / "fail_to_pass.json").read_text())
p2p = json.loads((tests_dir / "pass_to_pass.json").read_text())

outcome = {}
if results.exists():
    for line in results.read_text().splitlines():
        rec = json.loads(line)
        if outcome.get(rec["nodeid"]) not in ("failed", "error"):
            outcome[rec["nodeid"]] = rec["outcome"]

regressions = [n for n in p2p if outcome.get(n) != "passed"]
feature_ok = [n for n in f2p if outcome.get(n) == "passed"]
reward = 0.0 if regressions else len(feature_ok) / len(f2p)
out.write_text(f"{reward}\\n")
print(json.dumps({"reward": reward,
                  "fail_to_pass_passed": f"{len(feature_ok)}/{len(f2p)}",
                  "pass_to_pass_failed_count": len(regressions),
                  "pass_to_pass_failed": regressions[:20]}, indent=2))
'''

_TEST_SH = '''#!/bin/bash
# Runs {name}'s test suite plus this task's feature tests, then writes the reward.
cd /app
cp /tests/test_feature.py {test_path}
rm -f /logs/verifier/results.jsonl
TF_REPORT=/logs/verifier/results.jsonl PYTHONPATH=/tests \\
  python -m pytest -p tf_report -p no:cacheprovider -q {tests} > /logs/verifier/pytest.log 2>&1
tail -n 3 /logs/verifier/pytest.log
python /tests/grade.py /logs/verifier/results.jsonl /tests /logs/verifier/reward.txt
'''

_SOLVE_SH = '''#!/bin/bash
# Reference solution: apply the patch to the repository at base_commit.
set -euo pipefail
cd /app
git apply --whitespace=nowarn /solution/solution.patch
'''


def dockerfile(spec: RepoSpec) -> str:
    return (f"FROM {spec.docker_base}\n\n"
            f"# {spec.name} at the task's base commit ({spec.tag}). All existing tests pass here.\n"
            f"RUN git clone {spec.url} /app \\\n"
            f"    && cd /app && git checkout --quiet {spec.commit}\n\n"
            f"WORKDIR /app\n"
            f"RUN {spec.install}\n")


def solution_patch(root: Path, changes: dict[str, str]) -> str:
    parts = []
    for rel in sorted(changes):
        path = root / rel
        if path.is_file():
            parts.append(make_patch(rel, path.read_text(encoding="utf-8"), changes[rel]))
        else:
            diff = make_patch(rel, "", changes[rel]).splitlines(keepends=True)
            diff[0] = "--- /dev/null\n"
            parts.append("".join(diff))
    return "".join(parts)


def task_toml(spec: RepoSpec, feat: FeatureSpec, extra: dict) -> str:
    def q(s: str) -> str:
        return json.dumps(s)
    lines = ['schema_version = "1.4"', "artifacts = []", "", "[metadata]",
             f"repository = {q(spec.url.removesuffix('.git'))}",
             f"base_commit = {q(spec.commit)}",
             f"base_version = {q(spec.tag)}",
             f"license = {q(spec.license)}",
             'task_type = "feature"',
             f"title = {q(feat.title)}",
             f"area = {q(feat.area)}",
             f"difficulty = {q(feat.difficulty)}",
             'generator = "taskforge"']
    for k, v in extra.items():
        lines.append(f"{k} = {json.dumps(v)}")
    lines += ["", "[verifier]", "timeout_sec = 900.0", "", "[agent]", "timeout_sec = 3600.0", "",
              "[environment]", "build_timeout_sec = 1200.0", ""]
    return "\n".join(lines)


def write_task(task_dir: Path, spec: RepoSpec, root: Path, feat: FeatureSpec, changes: dict[str, str],
               test_module: str, instruction: str, fail_to_pass: list[str], pass_to_pass: list[str],
               extra_meta: dict) -> None:
    if task_dir.exists():
        shutil.rmtree(task_dir)
    (task_dir / "environment").mkdir(parents=True)
    (task_dir / "solution").mkdir()
    (task_dir / "tests").mkdir()
    w = lambda rel, text: (task_dir / rel).write_text(text, encoding="utf-8", newline="\n")  # noqa: E731
    w("instruction.md", instruction)
    w("task.toml", task_toml(spec, feat, extra_meta))
    w("environment/Dockerfile", dockerfile(spec))
    w("solution/solve.sh", _SOLVE_SH)
    w("solution/solution.patch", solution_patch(root, changes))
    w("tests/test.sh", _TEST_SH.format(name=spec.name, test_path=TEST_PATH, tests=spec.tests))
    w("tests/test_feature.py", test_module)
    w("tests/grade.py", _GRADE)
    w("tests/tf_report.py", _TF_REPORT)
    w("tests/fail_to_pass.json", json.dumps(sorted(fail_to_pass), indent=1) + "\n")
    w("tests/pass_to_pass.json", json.dumps(sorted(pass_to_pass), indent=1) + "\n")
    for rel in ("solution/solve.sh", "tests/test.sh"):
        (task_dir / rel).chmod(0o755)


# --- Docker baseline -------------------------------------------------------------------

def image_tag(spec: RepoSpec) -> str:
    return f"taskforge-{spec.name}-env:{spec.commit[:12]}"


def build_image(spec: RepoSpec) -> str:
    tag = image_tag(spec)
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "Dockerfile").write_text(dockerfile(spec), encoding="utf-8")
        subprocess.run(["docker", "build", "-q", "-t", tag, tmp], check=True, capture_output=True, text=True)
    return tag


def docker_baseline(spec: RepoSpec, runs: int = 3) -> tuple[set[str], int]:
    """Tests that pass in every one of ``runs`` runs inside the task environment image.

    This, not a local run, is what pass_to_pass must hold, because Harbor grades inside
    the image (some tests depend on the environment, such as the ``less`` pager)."""
    tag = build_image(spec)
    sets, total = [], 0
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "tf_report.py").write_text(_TF_REPORT, encoding="utf-8")
        for i in range(runs):
            subprocess.run(["docker", "run", "--rm", "-v", f"{tmp}:/tf", tag, "sh", "-c",
                            f"TF_REPORT=/tf/r{i}.jsonl PYTHONPATH=/tf python -m pytest -p tf_report "
                            f"-p no:cacheprovider -q {spec.tests} > /dev/null 2>&1; chmod a+r /tf/r{i}.jsonl"],
                           check=False, capture_output=True)
            passed, seen = set(), set()
            for line in Path(tmp, f"r{i}.jsonl").read_text().splitlines():
                rec = json.loads(line)
                seen.add(rec["nodeid"])
                if rec["outcome"] == "passed":
                    passed.add(rec["nodeid"])
            sets.append(passed)
            total = max(total, len(seen))
    return set.intersection(*sets), total


# --- Harbor ------------------------------------------------------------------------------

def harbor_run(task_dir: Path, agent: str, out_dir: Path, harbor: str = "harbor") -> dict:
    """Run one Harbor trial and return {"reward": float|None, "error": str, "log": path}."""
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [harbor, "run", "-p", str(task_dir), "-a", agent, "-k", "1", "-o", str(out_dir),
           "--no-delete", "-y"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    trials = sorted(out_dir.glob("*/*/result.json"), key=lambda p: p.stat().st_mtime)
    if not trials:
        return {"reward": None, "error": (proc.stdout + proc.stderr)[-1500:], "log": ""}
    res = json.loads(trials[-1].read_text())
    reward = ((res.get("verifier_result") or {}).get("rewards") or {}).get("reward")
    err = res.get("exception_info") or {}
    stdout = trials[-1].parent / "verifier" / "test-stdout.txt"
    return {"reward": reward, "error": (err.get("exception_message") or "")[:500] if err else "",
            "log": str(stdout) if stdout.exists() else "",
            "grade": stdout.read_text()[-1200:] if stdout.exists() else ""}
