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
from .package import task_id, write_task
from .patching import make_patch
from .remove import stub_source
from .requirement import difficulty, llm_requirement, template_requirement
from .target import Target
from .testmap import build_test_map
from .validate import Baseline, validate


def log(msg: str) -> None:
    print(msg, flush=True)


def build(target_dir: str, out_dir: str, seed: int = 7, limit: int | None = None,
          hide_docstrings: bool = False, requirements: str = "template",
          model: str | None = None) -> dict:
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

    log(f"[1/5] Mapping tests to code in {target.name} {target.version} ...")
    test_map = build_test_map(target)

    log("[2/5] Mining candidate features ...")
    cands, rejected = find_candidates(target.root, target.source_files(), test_map)
    rng = random.Random(seed)
    order = sorted(cands, key=lambda c: (c.file, c.qualname))
    rng.shuffle(order)
    if limit:
        order = order[:limit]
    log(f"      {len(cands)} candidates, {len(rejected)} functions skipped, validating {len(order)}")

    log("[3/5] Measuring the baseline (3 runs of the full suite) ...")
    base = Baseline.measure(target, runs=3)
    log(f"      {len(base.stable_pass)} stable tests, {len(base.flaky)} flaky, "
        f"{len(base.broken)} failing in this environment (both excluded)")
    for t in sorted(base.broken):
        log(f"      not passing here: {t} (check requirements.txt is installed)")

    log("[4/5] Removing and validating each feature ...")
    accepted, results = [], []
    for i, cand in enumerate(order, 1):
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

    log("[5/5] Writing summary and manifest ...")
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
        "candidates_validated": results,
        "tasks_accepted": accepted,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    if llm is not None:
        log(f"      Gemini: {llm.calls} new calls, {llm.cache_hits} answered from cache")
    man = write_manifest(out)
    (out / "run_log.json").write_text(json.dumps({"seconds": round(time.time() - started, 1),
                                                 "finished_at": time.strftime("%Y-%m-%dT%H:%M:%S")},
                                                indent=2), encoding="utf-8")
    log(f"Done: {len(accepted)} of {len(order)} candidates became tasks. Manifest digest {man['digest'][:16]}")
    return summary
