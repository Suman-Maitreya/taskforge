"""Write-the-tests tasks: the tests for a feature are removed and must be written again.

A submission is graded by mutation testing. It must pass on the real code, and it
must fail on each of a few hidden faulty versions of the feature (one-token bugs
from ``mutate``). The removed tests are the reference solution and catch them all.
"""
from __future__ import annotations

import ast
import random
from collections import defaultdict
from dataclasses import dataclass, field

from .candidates import Candidate
from .mutate import Mutation, apply_mutation, find_mutations
from .patching import apply_patch, make_patch
from .runner import run_tests
from .target import Target
from .validate import Baseline
from .workspace import workspace

MAX_REMOVED_TESTS = 15
MAX_TEST_FILES = 2
MUTANTS_PER_TASK = 4
MIN_MUTANTS = 2


def split_selector(sel: str) -> tuple[str, str | None, str]:
    """``tests/t.py::TestX::test_y[p]`` -> (``tests/t.py``, ``TestX``, ``test_y``)."""
    parts = sel.split("::")
    name = parts[-1].split("[", 1)[0]
    cls = parts[1] if len(parts) == 3 else None
    return parts[0], cls, name


def group_by_file(selectors: list[str]) -> dict[str, set[tuple[str | None, str]]]:
    out: dict[str, set[tuple[str | None, str]]] = defaultdict(set)
    for s in selectors:
        f, cls, name = split_selector(s)
        out[f].add((cls, name))
    return dict(out)


def remove_tests(text: str, names: set[tuple[str | None, str]]) -> str:
    """Delete the named test functions (with their decorators) from a test module.
    A class left with no body gets ``pass`` so the module still imports."""
    tree = ast.parse(text)
    lines = text.splitlines(keepends=True)
    spans: list[tuple[int, int]] = []
    emptied: list[ast.ClassDef] = []

    def span(node: ast.AST) -> tuple[int, int]:
        start = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])
        return start, node.end_lineno

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and (None, node.name) in names:
            spans.append(span(node))
        elif isinstance(node, ast.ClassDef):
            hit = [m for m in node.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))
                   and (node.name, m.name) in names]
            spans.extend(span(m) for m in hit)
            if hit and len(hit) == len(node.body):
                emptied.append(node)
    drop = set()
    for a, b in spans:
        drop.update(range(a, b + 1))
    # an emptied class gets "pass" right before where its first method started
    insert_after = {span(cls.body[0])[0] - 1: " " * (cls.col_offset + 4) for cls in emptied}
    out = []
    for i, line in enumerate(lines, 1):
        if i not in drop:
            out.append(line)
        if i in insert_after:
            out.append(f"{insert_after[i]}pass  # tests removed: write them again\n")
    # squeeze runs of 3+ blank lines left behind by removed functions
    text_out, blanks = [], 0
    for line in out:
        blanks = blanks + 1 if not line.strip() else 0
        if blanks <= 2:
            text_out.append(line)
    return "".join(text_out).rstrip("\n") + "\n"


@dataclass
class TestTaskVerdict:
    accepted: bool
    reason: str
    removed_tests: list[str] = field(default_factory=list)
    mutants: list[Mutation] = field(default_factory=list)
    starter_kills: int = 0
    reference_kills: int = 0
    reference_passes: int = 0
    starter_patch: str = ""
    reference_patch: str = ""
    mutant_patches: list[str] = field(default_factory=list)
    pass_to_pass_count: int = 0


def build_test_task(target: Target, base: Baseline, cand: Candidate, fail_to_pass: list[str],
                    seed: int, repeats: int = 3) -> TestTaskVerdict:
    """Turn an accepted implement-feature candidate into a write-tests task, or say why not."""
    if len(fail_to_pass) > MAX_REMOVED_TESTS:
        return TestTaskVerdict(False, f"too many tests to remove ({len(fail_to_pass)})")
    by_file = group_by_file(fail_to_pass)
    if len(by_file) > MAX_TEST_FILES:
        return TestTaskVerdict(False, f"tests spread over {len(by_file)} files")

    # 1. Remove the feature's tests. Removing a function removes all its parameter cases.
    originals = {f: (target.root / f).read_text(encoding="utf-8") for f in sorted(by_file)}
    starters = {f: remove_tests(originals[f], by_file[f]) for f in originals}
    removed = sorted(n for n in base.stable_pass
                     if any(n.startswith(f + "::") for f in by_file)
                     and (split_selector(n)[1], split_selector(n)[2]) in by_file[split_selector(n)[0]])
    with workspace(target.root, starters) as ws:
        starter_run = run_tests(ws, [target.tests])
    if starter_run.failed():
        return TestTaskVerdict(False, "suite fails once the tests are removed")
    left = base.stable_pass - set(removed)
    if not left <= starter_run.passed():
        return TestTaskVerdict(False, "removing the tests changed other tests")

    # 2. Pick hidden mutants of the feature that the original tests catch.
    src = (target.root / cand.file).read_text(encoding="utf-8")
    muts = find_mutations(src, cand)
    random.Random(f"{seed}:tests:{cand.id_slug}").shuffle(muts)
    chosen: list[Mutation] = []
    for m in muts[:MUTANTS_PER_TASK * 3]:
        with workspace(target.root, {cand.file: apply_mutation(src, m)}) as ws:
            run = run_tests(ws, removed)
            if run.failed() and not run.timed_out:  # a hanging mutant would stall grading
                chosen.append(m)
        if len(chosen) == MUTANTS_PER_TASK:
            break
    if len(chosen) < MIN_MUTANTS:
        return TestTaskVerdict(False, f"only {len(chosen)} catchable mutants", removed_tests=removed)

    # 3. How many does the suite still catch without the removed tests? Must leave work to do.
    starter_kills = 0
    for m in chosen:
        with workspace(target.root, {**starters, cand.file: apply_mutation(src, m)}) as ws:
            if run_tests(ws, [target.tests]).failed():
                starter_kills += 1
    if starter_kills == len(chosen):
        return TestTaskVerdict(False, "other tests already catch every mutant", removed_tests=removed)

    # 4. Reference = the removed tests put back: passes 3/3 on the real code, catches every mutant.
    sp = "".join(make_patch(f, originals[f], starters[f]) for f in originals)
    rp = "".join(make_patch(f, starters[f], originals[f]) for f in originals)
    back = apply_patch(starters, rp)
    if back != originals:
        return TestTaskVerdict(False, "reference patch does not restore the tests")
    passes = 0
    with workspace(target.root, back) as ws:
        for _ in range(repeats):
            if not run_tests(ws, [target.tests]).failed():
                passes += 1
    ref_kills = 0
    for m in chosen:
        with workspace(target.root, {**back, cand.file: apply_mutation(src, m)}) as ws:
            if run_tests(ws, [target.tests]).failed():
                ref_kills += 1
    ok = passes == repeats and ref_kills == len(chosen)
    reason = "ok" if ok else f"reference passed {passes}/{repeats}, caught {ref_kills}/{len(chosen)}"
    return TestTaskVerdict(ok, reason, removed_tests=removed, mutants=chosen,
                           starter_kills=starter_kills, reference_kills=ref_kills,
                           reference_passes=passes, starter_patch=sp, reference_patch=rp,
                           mutant_patches=[make_patch(cand.file, src, apply_mutation(src, m))
                                           for m in chosen],
                           pass_to_pass_count=len(left))
