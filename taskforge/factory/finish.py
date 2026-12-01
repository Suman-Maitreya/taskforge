"""Finish a run made with --no-harbor: Harbor-check its task packages on a machine with Docker.

Generation needs the model key and validation needs Docker, and they need not be on the same
machine. This step takes the task packages a --no-harbor run wrote, narrows each task's
pass_to_pass to the tests that pass inside the task image (a local machine can pass tests the
image cannot, such as pager tests without ``less``), runs Harbor's nop and oracle agents, and
keeps only the tasks that score nop 0.0 and oracle 1.0. The summary and manifest are updated."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from ..manifest import write_manifest
from .harbor import docker_baseline, harbor_run
from .repo import RepoSpec, checkout


def narrow_pass_to_pass(p2p: list[str], env_pass: set[str], root: Path) -> list[str]:
    """Keep upstream tests that pass in the image, and every test from a file the task adds."""
    def upstream(nodeid: str) -> bool:
        return (root / nodeid.split("::", 1)[0]).is_file()
    return sorted(t for t in p2p if t in env_pass or not upstream(t))


def harbor_check(out: str, repo_file: str = "repos/click.json", harbor: str = "harbor",
                 workdir: str = ".cache/repos", log=print) -> dict:
    out_dir = Path(out)
    spec = RepoSpec.load(repo_file)
    summary_path = out_dir / "summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    if summary["repository"]["commit"] != spec.commit:
        raise SystemExit(f"{out} was made from {summary['repository']['commit'][:12]}, "
                         f"but {repo_file} pins {spec.commit[:12]}")
    root = checkout(spec, Path(workdir) / spec.name)

    log("[1/3] Building the task environment image and measuring its baseline (3 runs) ...")
    env_pass, env_total = docker_baseline(spec)
    log(f"      {len(env_pass)} of {env_total} tests pass in all 3 runs inside the image")

    log("[2/3] Running Harbor's nop and oracle agents on every task ...")
    by_id = {c["id"]: c for c in summary["candidates"]}
    results = {}
    for task_dir in sorted(p for p in (out_dir / "tasks").iterdir() if p.is_dir()):
        tid = task_dir.name
        p2p_file = task_dir / "tests" / "pass_to_pass.json"
        new_file = task_dir / "tests" / "pass_to_pass.new.json"  # a slim copy: only the task's own tests
        if new_file.is_file() and not p2p_file.is_file():
            p2p = json.loads(new_file.read_text(encoding="utf-8"))
            new_file.unlink()
            p2p = sorted(env_pass | set(p2p))
        else:
            p2p = json.loads(p2p_file.read_text(encoding="utf-8"))
        narrowed = narrow_pass_to_pass(p2p, env_pass, root)
        p2p_file.write_text(json.dumps(narrowed, indent=1) + "\n", encoding="utf-8")
        runs = out_dir / "harbor_runs" / tid
        nop = harbor_run(task_dir, "nop", runs / "nop", harbor)
        oracle = harbor_run(task_dir, "oracle", runs / "oracle", harbor)
        ok = nop["reward"] == 0.0 and oracle["reward"] == 1.0
        rec = by_id.get(tid, {})
        rec["harbor"] = {"nop": nop["reward"], "oracle": oracle["reward"],
                         "pass_to_pass": {"before": len(p2p), "after": len(narrowed)}}
        val_file = task_dir / "validation.json"
        val = json.loads(val_file.read_text(encoding="utf-8")) if val_file.is_file() else {
            "fail_to_pass": rec.get("fail_to_pass"),
            "mutants": {"total": rec.get("mutants"), "killed": rec.get("mutants_killed"),
                        "survived": rec.get("survivors")}}
        val.update(nop_reward=nop["reward"], oracle_reward=oracle["reward"])
        val_file.write_text(json.dumps(val, indent=1) + "\n", encoding="utf-8")
        log(f"      {'KEEP' if ok else 'drop'} {tid[:60]:60s} nop={nop['reward']} oracle={oracle['reward']} "
            f"p2p {len(p2p)}->{len(narrowed)}"
            + ("" if ok else f" {(nop['error'] or oracle['error'])[:120]} {oracle.get('grade', '')[-200:]}"))
        if not ok:
            shutil.rmtree(task_dir)
            rec.update(accepted=False, stage="harbor", reason=f"nop={nop['reward']} oracle={oracle['reward']}")
        results[tid] = ok

    log("[3/3] Updating summary and manifest ...")
    summary["checks"]["harbor"] = True
    summary["baseline"].update(image_stable_pass=len(env_pass), image_tests_seen=env_total)
    summary["tasks_accepted"] = [c["id"] for c in summary["candidates"] if c.get("accepted")]
    summary_path.write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    man = write_manifest(out_dir)
    log(f"Done: {sum(results.values())} of {len(results)} tasks pass Harbor. "
        f"Manifest digest {man['digest'][:16]}")
    return results
