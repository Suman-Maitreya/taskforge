"""Orchestrating a factory run: repository in, validated Harbor tasks out."""
from __future__ import annotations

import json
import random
import re
import shutil
import time
from pathlib import Path

from .. import __version__
from ..llm import LLMError
from ..manifest import write_manifest
from ..requirement import check_leak
from .check import MIN_FAIL_TO_PASS, MIN_KILL_RATE, MUTANTS, check_feature, measure_baseline
from .edits import EditError, apply_edits, parse_edits
from .generate import (TEST_PATH, FeatureSpec, Implementation, implement, propose, repair,
                       template_instruction, write_instruction)
from .harbor import docker_baseline, harbor_run, solution_patch, write_task
from .repo import RepoSpec, checkout, exists_upstream, test_python

SIMILARITY_LIMIT = 0.35


def _words(text: str) -> set[str]:
    stop = {"the", "a", "an", "to", "of", "and", "or", "is", "be", "in", "on", "for", "with", "when",
            "that", "it", "its", "as", "by", "if", "are", "not", "this", "new", "option", "click"}
    return {w for w in re.findall(r"[a-z_]{3,}", text.lower()) if w not in stop}


def similarity(a: FeatureSpec, b: FeatureSpec) -> float:
    wa, wb = _words(a.title + " " + " ".join(a.behaviour)), _words(b.title + " " + " ".join(b.behaviour))
    return len(wa & wb) / len(wa | wb) if wa and wb else 0.0


def added_code(root: Path, changes: dict[str, str]) -> str:
    patch = solution_patch(root, changes)
    return "\n".join(ln[1:] for ln in patch.splitlines() if ln.startswith("+") and not ln.startswith("+++"))


def build_features(repo_file: str, out: str, n: int = 5, seed: int = 7, workdir: str = ".cache/repos",
                   llm=None, harbor: str | None = "harbor", repairs: int = 2, max_candidates: int = 18,
                   log=print) -> dict:
    spec = RepoSpec.load(repo_file)
    out_dir = Path(out)
    tasks_dir = out_dir / "tasks"
    if out_dir.exists():
        shutil.rmtree(out_dir)
    tasks_dir.mkdir(parents=True)
    t0 = time.time()

    log(f"[1/6] Checking out {spec.name} {spec.tag} ({spec.commit[:12]}) ...")
    root = checkout(spec, Path(workdir) / spec.name)

    log("[2/6] Setting up a test environment and measuring the baseline (3 runs of the full suite) ...")
    python = test_python(spec, root, Path(workdir).parent / "venvs" / spec.name)
    base = measure_baseline(root, spec.tests, spec.pythonpath, python=python)
    log(f"      {len(base.stable_pass)} tests pass in all 3 runs")

    env_pass, env_total = set(), 0
    if harbor:
        log("[3/6] Building the task environment image and measuring its baseline (3 runs) ...")
        env_pass, env_total = docker_baseline(spec)
        log(f"      {len(env_pass)} of {env_total} tests pass in all 3 runs inside the image "
            f"({env_total - len(env_pass)} environment-dependent or skipped tests excluded)")
    else:
        log("[3/6] Skipping the Docker/Harbor steps (--no-harbor)")

    log(f"[4/6] Generating features until {n} pass every check ...")
    rng = random.Random(seed)
    areas = list(spec.areas)
    rng.shuffle(areas)
    accepted: list[FeatureSpec] = []
    candidates: list[dict] = []
    proposals: dict[str, list[FeatureSpec]] = {}
    used_areas: set[str] = set()
    tried = 0
    rounds = 0
    while len(accepted) < n and tried < max_candidates and rounds < 3:
        rounds += 1
        for area in areas:
            if len(accepted) >= n or tried >= max_candidates:
                break
            if area.id in used_areas and rounds == 1:
                continue
            if area.id not in proposals:
                try:
                    proposals[area.id] = propose(llm, spec, root, area, [f.title for f in accepted])
                except (LLMError, ValueError, KeyError) as e:
                    log(f"      [{area.id}] could not get proposals: {e}")
                    proposals[area.id] = []
            queue = proposals[area.id]
            while queue:
                feat = queue.pop(0)
                tried += 1
                rec = _try_feature(llm, spec, root, base, env_pass, feat, accepted, tasks_dir, out_dir,
                                   seed, harbor, repairs, log, python)
                candidates.append(rec)
                if rec["accepted"]:
                    accepted.append(feat)
                    used_areas.add(area.id)
                    break
                if tried >= max_candidates:
                    break

    log("[5/6] Writing summary and manifest ...")
    summary = {
        "taskforge_version": __version__,
        "repository": {"name": spec.name, "url": spec.url, "tag": spec.tag, "commit": spec.commit,
                       "license": spec.license},
        "seed": seed,
        "model": getattr(llm, "model", None),
        "checks": {"min_fail_to_pass": MIN_FAIL_TO_PASS, "mutants_per_task": MUTANTS,
                   "min_kill_rate": MIN_KILL_RATE, "reference_runs": 3, "repairs": repairs,
                   "harbor": bool(harbor)},
        "baseline": {"local_stable_pass": len(base.stable_pass), "image_stable_pass": len(env_pass),
                     "image_tests_seen": env_total},
        "candidates": candidates,
        "tasks_accepted": [c["id"] for c in candidates if c["accepted"]],
        "similarity": [[round(similarity(a, b), 2) for b in accepted] for a in accepted],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    man = write_manifest(out_dir)
    (out_dir / "run_log.json").write_text(json.dumps({"seconds": round(time.time() - t0),
                                                      "llm_calls": getattr(llm, "calls", 0),
                                                      "llm_cache_hits": getattr(llm, "cache_hits", 0)},
                                                     indent=1), encoding="utf-8")
    log(f"[6/6] Done: {len(accepted)} tasks from {len(candidates)} candidates in "
        f"{round(time.time() - t0)}s. Manifest digest {man['digest'][:16]}")
    return summary


def _try_feature(llm, spec, root, base, env_pass, feat: FeatureSpec, accepted, tasks_dir, out_dir,
                 seed, harbor, repairs, log, python=None) -> dict:
    tid = f"{spec.name}__{feat.slug}"
    rec = {"id": tid, "area": feat.area, "title": feat.title, "spec": feat.as_dict(), "accepted": False,
           "attempts": 0, "stage": "", "reason": ""}

    def reject(stage: str, reason: str) -> dict:
        rec.update(stage=stage, reason=reason)
        log(f"      drop {tid[:60]:60s} {stage}: {reason[:90]}")
        return rec

    # Novelty and variety, before spending any more model calls.
    clash = exists_upstream(root, feat.new_names, spec.package_dir)
    if clash:
        return reject("novelty", f"already exists upstream: {', '.join(clash[:3])}")
    for other in accepted:
        if similarity(feat, other) > SIMILARITY_LIMIT:
            return reject("variety", f"too similar to '{other.title}' ({similarity(feat, other):.2f})")

    impl: Implementation | None = None
    problem = ""
    check = None
    changes: dict[str, str] = {}
    for attempt in range(repairs + 1):
        rec["attempts"] = attempt + 1
        try:
            impl = implement(llm, spec, root, feat) if impl is None else repair(llm, spec, root, feat, impl, problem)
        except (LLMError, ValueError, KeyError) as e:
            return reject("generate", f"model call failed: {e}")
        try:
            changes = apply_edits(root, parse_edits(impl.edits), (spec.package_dir + "/",))
        except EditError as e:
            problem = f"The edits could not be applied: {e}"
            continue
        if not changes:
            problem = "No library files were changed."
            continue
        check = check_feature(root, base, spec.tests, spec.pythonpath, changes, impl.test_module,
                              seed=f"{seed}:{tid}", python=python)
        if check.ok:
            break
        problem = f"{check.reason}\n{check.detail}"
    if check is None or not check.ok:
        return reject(check.stage if check else "edits", (check.reason if check else problem)[:300])

    rec.update(fail_to_pass=len(check.fail_to_pass), mutants=check.mutants_total,
               mutants_killed=check.mutants_killed, survivors=check.survivors,
               files_changed=sorted(changes))

    # The instruction: from the model, checked for leaks; else a template.
    body = added_code(root, changes)
    try:
        instruction = write_instruction(llm, spec, feat, impl.test_module)
        leak = check_leak(instruction, body)
    except LLMError as e:
        instruction, leak = "", f"model call failed: {e}"
    if leak:
        rec["instruction_note"] = f"model text rejected ({leak}); template used"
        instruction = template_instruction(spec, feat)
    else:
        rec["instruction_note"] = "model text passed the leak check"

    # Package. pass_to_pass = tests stable in the image (or locally) plus new tests that
    # already pass before the change (they guard existing behaviour).
    p2p = sorted((env_pass or base.stable_pass) | set(check.new_pass_before))
    task_dir = tasks_dir / tid
    write_task(task_dir, spec, root, feat, changes, impl.test_module, instruction,
               check.fail_to_pass, p2p,
               {"fail_to_pass_count": len(check.fail_to_pass), "mutants_killed": check.mutants_killed,
                "mutants_total": check.mutants_total})

    if harbor:
        runs = out_dir / "harbor_runs" / tid
        nop = harbor_run(task_dir, "nop", runs / "nop", harbor)
        oracle = harbor_run(task_dir, "oracle", runs / "oracle", harbor)
        rec["harbor"] = {"nop": nop["reward"], "oracle": oracle["reward"]}
        (task_dir / "validation.json").write_text(json.dumps(
            {"nop_reward": nop["reward"], "oracle_reward": oracle["reward"],
             "local_reference_runs": f"{check.after_passes}/{check.after_runs}",
             "fail_to_pass": len(check.fail_to_pass),
             "mutants": {"total": check.mutants_total, "killed": check.mutants_killed,
                         "tried": check.mutant_labels, "survived": check.survivors}}, indent=1) + "\n",
            encoding="utf-8")
        if nop["reward"] != 0.0 or oracle["reward"] != 1.0:
            shutil.rmtree(task_dir)
            return reject("harbor", f"nop={nop['reward']} oracle={oracle['reward']} {nop['error'] or oracle['error']}"
                          f" {oracle.get('grade', '')[-300:]}")
    rec.update(accepted=True, stage="ok", reason="ok")
    log(f"      KEEP {tid[:60]:60s} f2p={len(check.fail_to_pass)} mutants {check.mutants_killed}/"
        f"{check.mutants_total}" + (f" harbor nop={rec['harbor']['nop']} oracle={rec['harbor']['oracle']}"
                                     if harbor else ""))
    return rec
