"""Command line interface: ``python -m taskforge <command>``."""
from __future__ import annotations

import argparse
import json
import sys


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="taskforge", description="Coding task factory")
    sub = p.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build", help="generate and validate tasks from a target codebase")
    b.add_argument("--target", default="targets/tinydb")
    b.add_argument("--out", default=None, help="output folder (default: out/<target name>)")
    b.add_argument("--seed", type=int, default=7)
    b.add_argument("--limit", type=int, default=None, help="validate at most N candidates")
    b.add_argument("--hide-docstrings", action="store_true", help="harder tasks: remove docstrings too")
    b.add_argument("--requirements", choices=["template", "gemini"], default="template",
                   help="who writes requirement.md (gemini needs GEMINI_API_KEY in .env)")
    b.add_argument("--model", default=None, help="Gemini model (default: picked automatically)")
    b.add_argument("--types", default="implement,bugfix,tests",
                   help="task types to make, comma separated: implement, bugfix, tests")

    f = sub.add_parser("features", help="generate new-feature tasks for a repository, as Harbor tasks")
    f.add_argument("--repo", default="repos/click.json", help="repository spec (JSON)")
    f.add_argument("--out", default=None, help="output folder (default: out/<repo name>-features)")
    f.add_argument("-n", type=int, default=5, help="number of tasks to produce")
    f.add_argument("--seed", type=int, default=7)
    f.add_argument("--model", default=None, help="Gemini model (default: GEMINI_MODEL or automatic)")
    f.add_argument("--workdir", default=".cache/repos", help="where the repository is cloned")
    f.add_argument("--harbor", default="harbor", help="Harbor CLI to run nop/oracle checks with")
    f.add_argument("--no-harbor", action="store_true", help="skip Docker and Harbor (local checks only)")
    f.add_argument("--repairs", type=int, default=2, help="repair rounds per feature")
    f.add_argument("--max-candidates", type=int, default=18)

    h = sub.add_parser("harbor-check", help="Harbor-check the tasks of a --no-harbor features run")
    h.add_argument("out_dir")
    h.add_argument("--repo", default="repos/click.json", help="repository spec (JSON)")
    h.add_argument("--harbor", default="harbor", help="Harbor CLI to run nop/oracle checks with")
    h.add_argument("--workdir", default=".cache/repos", help="where the repository is cloned")

    v = sub.add_parser("verify", help="check a solution patch against a task")
    v.add_argument("task_dir")
    v.add_argument("--target", default="targets/tinydb")
    v.add_argument("--solution", default=None, help="patch to test (default: the reference)")

    sub.add_parser("models", help="list the Gemini models your key can use")

    r = sub.add_parser("report", help="write an HTML evidence report for an output folder")
    r.add_argument("out_dir")
    r.add_argument("--compare", default=None, help="another output folder to check is identical")
    r.add_argument("--html", default=None, help="where to write it (default: OUT_DIR/report.html)")

    m = sub.add_parser("manifest", help="recompute an output folder's hash manifest")
    m.add_argument("out_dir")

    args = p.parse_args(argv)
    if args.cmd == "build":
        from .pipeline import build
        from .target import Target
        out = args.out or f"out/{Target.load(args.target).name}"
        build(args.target, out, seed=args.seed, limit=args.limit,
              hide_docstrings=args.hide_docstrings, requirements=args.requirements,
              model=args.model, types=tuple(t.strip() for t in args.types.split(",") if t.strip()))
    elif args.cmd == "harbor-check":
        from .factory.finish import harbor_check
        results = harbor_check(args.out_dir, args.repo, args.harbor, args.workdir)
        return 0 if results and all(results.values()) else 1
    elif args.cmd == "features":
        from .factory.pipeline import build_features
        from .factory.repo import RepoSpec
        from .llm import Gemini
        name = RepoSpec.load(args.repo).name
        llm = Gemini(model=args.model)
        if llm.api_key:
            llm.resolve_model()
        build_features(args.repo, args.out or f"out/{name}-features", n=args.n, seed=args.seed,
                       workdir=args.workdir, llm=llm, harbor=None if args.no_harbor else args.harbor,
                       repairs=args.repairs, max_candidates=args.max_candidates)
    elif args.cmd == "verify":
        from .verify import verify
        res = verify(args.task_dir, args.target, args.solution)
        print(json.dumps(res, indent=2))
        return 0 if res["resolved"] else 1
    elif args.cmd == "models":
        from .llm import Gemini, pick_model
        names = Gemini().list_models()
        print("\n".join(names))
        print(f"\nTaskForge would pick: {pick_model(names)} (override with GEMINI_MODEL in .env)")
    elif args.cmd == "report":
        from .report import write_report
        print(write_report(args.out_dir, args.compare, args.html))
    elif args.cmd == "manifest":
        from pathlib import Path
        from .manifest import build_manifest
        print(json.dumps(build_manifest(Path(args.out_dir)), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
