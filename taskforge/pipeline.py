"""The end-to-end factory: map, mine, remove, validate, package."""
from __future__ import annotations

import json
import random
import shutil
import time
from pathlib import Path

from . import __version__
from .candidates import find_candidates
from .manifest import write_manifest
from .mutate import apply_mutation, find_mutations
from .writetests import build_test_task, group_by_file
from .package import bug_task_id, task_id, tests_task_id, write_task, write_test_task
from .patching import make_patch
from .remove import stub_source
from .requirement import bug_difficulty, bug_report, tests_requirement, difficulty, llm_requirement, template_requirement
from .target import Target
from .testmap import build_test_map
from .validate import Baseline, validate


def log(msg: str) -> None:
    print(msg, flush=True)


def build(target_dir: str, out_dir: str, seed: int = 7, limit: int | None = None,
          hide_docstrings: bool = False, requirements: str = "template",
          model: str | None = None, max_bug_tries: int = 2, types: tuple[str, ...] = ("implement", "bugfix", "tests")) -> dict:
    started = time.time()
    target = Target.load(target_dir)
    out = Path(out_dir)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    keep_doc = not hide_docstrings
    llm = None
    if requirements == "gemini":
        from .llm import Gemini
        llm = Gemini(model=model)
        if not llm.api_key:
            raise SystemExit("--requirements gemini needs GEMINI_API_KEY in .env")
        llm.resolve_model()
        log(f"Requirements: Gemini ({llm.model}), cached in {llm.cache_dir}")

    log(f"[1/7] Mapping tests to code in {target.name} {target.version} ...")
    test_map = build_test_map(target)

    log("[2/7] Mining candidate features ...")
    cands, rejected = find_candidates(target.root, target.source_files(), test_map)
    rng = random.Random(seed)
    order = sorted(cands, key=lambda c: (c.file, c.qualname))
    rng.shuffle(order)
    if limit:
        order = order[:limit]
    log(f"      {len(cands)} candidates, {len(rejected)} functions skipped, validating {len(order)}")

    log("[3/7] Measuring the baseline (3 runs of the full suite) ...")
    base = Baseline.measure(target, runs=3)
    log(f"      {len(base.stable_pass)} stable tests, {len(base.flaky)} flaky, "
        f"{len(base.broken)} failing or skipped here (both excluded)")
    for t in sorted(base.broken):
        log(f"      not passing here: {t} (skipped on this Python, or a missing dependency)")

    log("[4/7] Removing and validating each feature ...")
    accepted, results = [], []
    feature_tests: dict[str, list[str]] = {}   # candidate -> tests that fail without it
    for i, cand in enumerate(order if {"implement", "tests"} & set(types) else [], 1):
        original = (target.root / cand.file).read_text(encoding="utf-8")
        starter = stub_source(original, cand, keep_docstring=keep_doc)
        sp, rp = make_patch(cand.file, original, starter), make_patch(cand.file, starter, original)
        verdict = validate(target, base, cand, original, starter, sp, rp)
        tid = task_id(target, cand, keep_doc)
        results.append({"id": tid, "file": cand.file, "symbol": cand.qualname,
                        "accepted": verdict.accepted, "reason": verdict.reason,
                        "fail_to_pass": len(verdict.fail_to_pass)})
        mark = "KEEP" if verdict.accepted else "drop"
        log(f"      [{i:>3}/{len(order)}] {mark} {cand.qualname:<40} {verdict.reason}")
        if verdict.accepted:
            feature_tests[cand.id_slug] = verdict.fail_to_pass
        if verdict.accepted and "implement" in types:
            level = difficulty(cand, keep_doc)
            if llm is not None:
                req, info = llm_requirement(llm, cand, original, target.root, target.name,
                                            target.version, verdict.fail_to_pass,
                                            verdict.pass_to_pass_count, keep_doc, level)
                if info.get("leak_check", "") and info["leak_check"].startswith("rejected"):
                    log(f"            requirement {info['leak_check']} -> template used")
                elif info.get("llm_error") and not getattr(llm, "_warned", False):
                    log(f"            LLM error, template used: {info['llm_error'][:160]}")
                    if llm._dead:
                        llm._warned = True  # say it once, not for every remaining task
            else:
                req = template_requirement(cand, target.name, target.version, verdict.fail_to_pass,
                                           verdict.pass_to_pass_count, keep_doc, level)
                info = {"requirement_source": "template", "leak_check": None}
            write_task(out, tid, target, cand, verdict, req, sp, rp, level, keep_doc, seed, info)
            accepted.append(tid)

    log("[5/7] Injecting a bug into each feature and validating ...")
    bug_results = []
    for i, cand in enumerate(order if "bugfix" in types else [], 1):
        original = (target.root / cand.file).read_text(encoding="utf-8")
        mutations = find_mutations(original, cand)
        # Each candidate gets its own seeded stream, so adding a candidate never reshuffles the rest.
        random.Random(f"{seed}:{cand.id_slug}").shuffle(mutations)
        verdict, tried = None, []
        for m in mutations[:max_bug_tries]:
            buggy = apply_mutation(original, m)
            sp, rp = make_patch(cand.file, original, buggy), make_patch(cand.file, buggy, original)
            verdict = validate(target, base, cand, original, buggy, sp, rp, what="bug")
            tried.append({"mutation": m.label, "reason": verdict.reason})
            if verdict.accepted:
                break
        tid = bug_task_id(target, cand)
        ok = bool(verdict and verdict.accepted)
        reason = verdict.reason if verdict else "no mutable code in the body"
        bug_results.append({"id": tid, "file": cand.file, "symbol": cand.qualname,
                            "accepted": ok, "reason": reason, "mutants_tried": tried})
        log(f"      [{i:>3}/{len(order)}] {'KEEP' if ok else 'drop'} {cand.qualname:<40} "
            f"{reason} ({len(tried)} mutant{'s' if len(tried) != 1 else ''} tried)")
        if ok:
            level = bug_difficulty(cand)
            req = bug_report(cand, target.name, target.version, verdict.fail_to_pass,
                             verdict.pass_to_pass_count, level)
            write_task(out, tid, target, cand, verdict, req, sp, rp, level, True, seed,
                       {"requirement_source": "template", "leak_check": None},
                       task_type="fix_bug",
                       extra={"bug": {"operator": m.operator, "line": m.line,
                                      "mutants_tried": len(tried)}})
            accepted.append(tid)

    log("[6/7] Removing each feature's tests (write-tests tasks) ...")
    test_results = []
    test_cands = [c for c in order if c.id_slug in feature_tests] if "tests" in types else []
    for i, cand in enumerate(test_cands, 1):
        tv = build_test_task(target, base, cand, feature_tests[cand.id_slug], seed)
        tid = tests_task_id(target, cand)
        test_results.append({"id": tid, "file": cand.file, "symbol": cand.qualname,
                             "accepted": tv.accepted, "reason": tv.reason,
                             "mutants": len(tv.mutants), "starter_kills": tv.starter_kills})
        extra = (f" (suite without them catches {tv.starter_kills}/{len(tv.mutants)} mutants)"
                 if tv.accepted else "")
        log(f"      [{i:>3}/{len(test_cands)}] {'KEEP' if tv.accepted else 'drop'} "
            f"{cand.qualname:<40} {tv.reason}{extra}")
        if tv.accepted:
            files = sorted(group_by_file(tv.removed_tests))
            req = tests_requirement(cand, target.name, target.version, files,
                                    len(tv.removed_tests), len(tv.mutants), tv.starter_kills,
                                    keep_doc)
            write_test_task(out, tid, target, cand, tv, req, seed)
            accepted.append(tid)

    log("[7/7] Writing summary and manifest ...")
    summary = {
        "taskforge_version": __version__,
        "target": {"name": target.name, "version": target.version,
                   "sdist_sha256": target.meta.get("sdist_sha256")},
        "seed": seed, "limit": limit, "hide_docstrings": hide_docstrings,
        "requirements": requirements if llm is None else f"gemini:{llm.model}",
        "baseline": {"stable_tests": len(base.stable_pass), "flaky_tests": sorted(base.flaky),
                     "failing_in_environment": sorted(base.broken),
                     "runs": base.runs},
        "functions_skipped": rejected,
        "task_types": list(types),
        "candidates_validated": results,
        "bug_candidates_validated": bug_results,
        "test_candidates_validated": test_results,
        "tasks_accepted": accepted,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    if llm is not None:
        log(f"      Gemini: {llm.calls} new calls, {llm.cache_hits} answered from cache")
    man = write_manifest(out)
    (out / "run_log.json").write_text(json.dumps({"seconds": round(time.time() - started, 1),
                                                 "finished_at": time.strftime("%Y-%m-%dT%H:%M:%S")},
                                                indent=2), encoding="utf-8")
    n_impl = sum(r["accepted"] for r in results)
    n_bug = sum(r["accepted"] for r in bug_results)
    n_tests = sum(r["accepted"] for r in test_results)
    if "implement" not in types:
        n_impl = 0
    from .report import write_report
    write_report(str(out))
    log(f"      Evidence report: {out / 'report.html'}")
    log(f"Done: {len(accepted)} tasks ({n_impl} implement-feature, {n_bug} fix-bug, "
        f"{n_tests} write-tests) "
        f"from {len(order)} candidates. Manifest digest {man['digest'][:16]}")
    return summary
