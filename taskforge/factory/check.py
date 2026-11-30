"""Checking a generated feature locally, before it is packaged for Harbor.

A feature is kept only if, run against the real repository:
1. the new tests compile and at least MIN_FAIL_TO_PASS of them fail on the untouched code;
2. with the reference change applied, every new test and every previously passing test
   passes, in each of ``repeats`` runs;
3. the new tests catch most deliberately broken versions of the reference change
   (mutation testing), so they really check the feature rather than just exercise it.
"""
from __future__ import annotations

import ast
import difflib
import random
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace

from ..mutate import Mutation, apply_mutation, find_mutations
from ..runner import run_tests
from ..workspace import workspace
from .generate import TEST_PATH

MIN_FAIL_TO_PASS = 3
MUTANTS = 10
MIN_KILL_RATE = 0.6


@dataclass
class Baseline:
    stable_pass: set[str]
    runs: int


@dataclass
class CheckResult:
    ok: bool
    stage: str                  # where it stopped: compile / before / after / mutants / ok
    reason: str
    fail_to_pass: list[str] = field(default_factory=list)
    new_pass_before: list[str] = field(default_factory=list)
    after_runs: int = 0
    after_passes: int = 0
    mutants_total: int = 0
    mutants_killed: int = 0
    mutant_labels: list[str] = field(default_factory=list)
    survivors: list[str] = field(default_factory=list)
    detail: str = ""

    @property
    def kill_rate(self) -> float:
        return self.mutants_killed / self.mutants_total if self.mutants_total else 0.0


def measure_baseline(root: Path, tests: str, pythonpath: list[str], runs: int = 3,
                     python: str | None = None) -> Baseline:
    results = []
    with workspace(root) as ws:
        for _ in range(runs):
            r = run_tests(ws, [tests], pythonpath=pythonpath, python=python)
            if r.timed_out:
                raise RuntimeError("the unchanged test suite timed out")
            results.append(r.passed())
            if not results[-1]:
                raise RuntimeError("no test passes on the unchanged repository; is the test "
                                   "environment set up? pytest said:\n" + r.output[-1500:])
    return Baseline(stable_pass=set.intersection(*results), runs=runs)


def _new_ids(outcomes: dict[str, str]) -> dict[str, str]:
    return {k: v for k, v in outcomes.items() if k.startswith(TEST_PATH + "::")}


def _failure_excerpt(output: str, limit: int = 3500) -> str:
    keep = [ln for ln in output.splitlines()
            if ln.startswith(("E ", "FAILED", "ERROR", ">", "    def ", "SyntaxError", "ImportError"))
            or "Error" in ln]
    return "\n".join(keep)[-limit:] or output[-limit:]


def added_line_ranges(before: str, after: str) -> list[tuple[int, int]]:
    """1-based (first, last) line ranges in ``after`` that are new or changed."""
    sm = difflib.SequenceMatcher(a=before.splitlines(), b=after.splitlines(), autojunk=False)
    return [(j1 + 1, j2) for tag, _, _, j1, j2 in sm.get_opcodes() if tag in ("replace", "insert") and j2 > j1]


def feature_mutants(before: str, after: str) -> list[Mutation]:
    """One-token mutants (from ``taskforge.mutate``) on the lines the reference change added."""
    out: list[Mutation] = []
    for first, last in added_line_ranges(before, after):
        span = SimpleNamespace(keep_until=first - 1, end_line=last)
        out.extend(find_mutations(after, span))
    # drop mutants inside docstrings/comments: find_mutations only touches code tokens, but a
    # changed line may be a string; keep only mutants that change the compiled code
    good = []
    base = ast.dump(ast.parse(after))
    for m in out:
        try:
            if ast.dump(ast.parse(apply_mutation(after, m))) != base:
                good.append(m)
        except (SyntaxError, ValueError):
            continue
    return good


def check_feature(root: Path, base: Baseline, tests: str, pythonpath: list[str],
                  changes: dict[str, str], test_module: str, seed: str, repeats: int = 3,
                  python: str | None = None) -> CheckResult:
    # 0. The test module must at least be valid Python.
    try:
        compile(test_module, TEST_PATH, "exec")
    except SyntaxError as e:
        return CheckResult(False, "compile", f"test module does not compile: {e}")

    # 1. Before: untouched code + new tests. Enough new tests must fail; old ones must pass.
    with workspace(root, {TEST_PATH: test_module}) as ws:
        before = run_tests(ws, [TEST_PATH], pythonpath=pythonpath, python=python)
    new_before = _new_ids(before.outcomes)
    if not new_before:
        return CheckResult(False, "before", "no tests were collected from the test module",
                           detail=before.output[-3000:])
    f2p = sorted(k for k, v in new_before.items() if v in ("failed", "error"))
    passing_before = sorted(k for k, v in new_before.items() if v == "passed")
    if len(f2p) < MIN_FAIL_TO_PASS:
        return CheckResult(False, "before",
                           f"only {len(f2p)} new tests fail before the change (need {MIN_FAIL_TO_PASS}); "
                           "the tests do not exercise the new behaviour",
                           fail_to_pass=f2p, new_pass_before=passing_before)

    # 2. After: reference change + new tests, full suite, repeated.
    passes, last_problem = 0, ""
    with workspace(root, {**changes, TEST_PATH: test_module}) as ws:
        for _ in range(repeats):
            r = run_tests(ws, [tests], pythonpath=pythonpath, python=python)
            got = r.passed()
            missing_new = [t for t in f2p + passing_before if t not in got]
            broken_old = sorted(base.stable_pass - got)
            if r.timed_out:
                last_problem = "the test run timed out"
            elif missing_new or broken_old:
                last_problem = ""
                if missing_new:
                    last_problem += f"new tests failing with the change: {missing_new[:8]}\n"
                if broken_old:
                    last_problem += f"existing tests broken by the change: {broken_old[:8]}\n"
                last_problem += _failure_excerpt(r.output)
            else:
                passes += 1
                continue
            break
    if passes < repeats:
        return CheckResult(False, "after", "the reference change does not pass every test",
                           fail_to_pass=f2p, new_pass_before=passing_before,
                           after_runs=repeats, after_passes=passes, detail=last_problem)

    # 3. Mutation testing on the lines the change added.
    muts: list[tuple[str, Mutation]] = []
    for rel, after in changes.items():
        before_text = (root / rel).read_text(encoding="utf-8") if (root / rel).is_file() else ""
        muts.extend((rel, m) for m in feature_mutants(before_text, after))
    random.Random(seed).shuffle(muts)
    muts = muts[:MUTANTS]
    killed, survivors, labels = 0, [], []
    for rel, m in muts:
        mutated = {**changes, rel: apply_mutation(changes[rel], m), TEST_PATH: test_module}
        with workspace(root, mutated) as ws:
            r = run_tests(ws, [TEST_PATH], pythonpath=pythonpath, timeout=60, python=python)
        label = f"{rel}:{m.line} {m.old!r}->{m.new!r}"
        labels.append(label)
        if r.failed():
            killed += 1
        else:
            survivors.append(label)
    res = CheckResult(True, "ok", "ok", fail_to_pass=f2p, new_pass_before=passing_before,
                      after_runs=repeats, after_passes=passes, mutants_total=len(muts),
                      mutants_killed=killed, mutant_labels=labels, survivors=survivors)
    if muts and res.kill_rate < MIN_KILL_RATE:
        res.ok, res.stage = False, "mutants"
        res.reason = (f"the new tests catch only {killed} of {len(muts)} broken versions of the change "
                      f"(need {MIN_KILL_RATE:.0%})")
        res.detail = "Mutants the tests did not catch:\n" + "\n".join(survivors)
    return res
