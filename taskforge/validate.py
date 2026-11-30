"""Checking that a candidate makes a sound task by actually running the tests."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field

from .candidates import Candidate
from .patching import apply_patch
from .runner import run_tests
from .target import Target
from .workspace import workspace


def matches(nodeid: str, selectors: list[str]) -> bool:
    return any(nodeid == s or nodeid.startswith(s + "[") or nodeid.startswith(s + "::")
               for s in selectors)


@dataclass
class Baseline:
    stable_pass: set[str]
    flaky: set[str]          # outcome changed between runs
    broken: set[str]         # failed or skipped every run (e.g. a missing optional dependency)
    runs: int

    @classmethod
    def measure(cls, target: Target, runs: int = 3) -> "Baseline":
        results = []
        with workspace(target.root) as ws:
            for _ in range(runs):
                results.append(run_tests(ws, [target.tests]))
                if results[-1].timed_out:
                    raise RuntimeError("the unchanged test suite timed out; raise "
                                       "TASKFORGE_TEST_TIMEOUT (seconds) and try again")
        always = set.intersection(*(r.passed() for r in results))
        ever_pass = set.union(*(r.passed() for r in results))
        seen = set.union(*(set(r.outcomes) for r in results))
        return cls(stable_pass=always, flaky=ever_pass - always,
                   broken=seen - ever_pass, runs=runs)


@dataclass
class Verdict:
    accepted: bool
    reason: str
    fail_to_pass: list[str] = field(default_factory=list)
    pass_to_pass_count: int = 0
    collateral: list[str] = field(default_factory=list)
    reference_runs: int = 0
    reference_passes: int = 0
    starter_runs: int = 0
    starter_fails: int = 0

    def to_dict(self) -> dict:
        return asdict(self)


def validate(target: Target, base: Baseline, cand: Candidate, original: str, starter: str,
             starter_patch: str, reference_patch: str, repeats: int = 3,
             what: str = "removal") -> Verdict:
    rel = cand.file
    # 1. Starting state = pristine repo + starter patch (stub or injected bug).
    #    Run it twice: it must fail the same tests every time.
    starter_files = apply_patch({rel: original}, starter_patch)
    if starter_files[rel] != starter:
        return Verdict(False, f"starter patch does not reproduce the {what}")
    with workspace(target.root, starter_files) as ws:
        first = run_tests(ws, [target.tests])
        if first.timed_out:
            return Verdict(False, f"tests hang with this {what}", starter_runs=1)
        starter_runs = [first, run_tests(ws, [target.tests])]
    failed_every = set.intersection(*(r.failed() for r in starter_runs)) & base.stable_pass
    failed_any = set.union(*(r.failed() for r in starter_runs)) & base.stable_pass
    f2p = sorted(failed_every)
    if failed_any != failed_every:
        return Verdict(False, f"{what} fails tests inconsistently", fail_to_pass=f2p, starter_runs=2)
    if not f2p:
        return Verdict(False, f"no test notices the {what}", starter_runs=2)
    collateral = sorted(t for t in f2p if not matches(t, cand.tests))
    if collateral:
        return Verdict(False, "breaks tests beyond the feature (core code)", fail_to_pass=f2p,
                       collateral=collateral, starter_runs=2)
    p2p = base.stable_pass - set(f2p)

    # 2. Reference = starting state + reference patch. Must equal the original and pass, 3 of 3.
    ref_files = apply_patch(starter_files, reference_patch)
    if ref_files[rel] != original:
        return Verdict(False, "reference patch does not restore the original", fail_to_pass=f2p)
    passes = 0
    with workspace(target.root, ref_files) as ws:
        full = run_tests(ws, [target.tests])
        if set(f2p) | p2p <= full.passed():
            passes += 1
        for _ in range(repeats - 1):
            again = run_tests(ws, f2p)
            if set(f2p) <= again.passed():
                passes += 1
    ok = passes == repeats
    return Verdict(ok, "ok" if ok else f"reference passed only {passes} of {repeats} runs",
                   fail_to_pass=f2p, pass_to_pass_count=len(p2p),
                   reference_runs=repeats, reference_passes=passes,
                   starter_runs=2, starter_fails=len(f2p))
