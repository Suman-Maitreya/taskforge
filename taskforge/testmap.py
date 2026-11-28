"""Which tests execute which lines: a per-test coverage map of the target."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from .runner import _env
from .target import Target
from .workspace import workspace


def context_to_selector(ctx: str, root: Path) -> str | None:
    """Turn a coverage context like ``tests.test_tables.TestX.test_y`` into a pytest
    selector like ``tests/test_tables.py::TestX::test_y``."""
    parts = ctx.split(".")
    for i in range(len(parts) - 1, 0, -1):
        mod = Path(*parts[:i]).with_suffix(".py")
        if (root / mod).is_file():
            return mod.as_posix() + "::" + "::".join(parts[i:])
    return None


def build_test_map(target: Target) -> dict[str, dict[int, list[str]]]:
    """Return {source file: {line number: sorted pytest selectors that executed it}}."""
    with workspace(target.root) as ws, tempfile.TemporaryDirectory() as tmp:
        rc = Path(tmp) / "coveragerc"
        data = Path(tmp) / "cov.data"
        out = Path(tmp) / "cov.json"
        rc.write_text(
            "[run]\ndynamic_context = test_function\n"
            f"source = {target.package}\ndata_file = {data.as_posix()}\n",
            encoding="utf-8",
        )
        env = _env()
        run = subprocess.run(
            [sys.executable, "-m", "coverage", "run", f"--rcfile={rc}", "-m", "pytest",
             "-q", "-p", "no:cacheprovider", target.tests],
            cwd=ws, env=env, capture_output=True, text=True,
        )
        if run.returncode != 0:
            raise RuntimeError("target test suite does not pass cleanly:\n" + run.stdout[-3000:])
        subprocess.run(
            [sys.executable, "-m", "coverage", "json", f"--rcfile={rc}", "--show-contexts",
             "-o", str(out), "-q"],
            cwd=ws, env=env, check=True, capture_output=True, text=True,
        )
        report = json.loads(out.read_text(encoding="utf-8"))
        result: dict[str, dict[int, list[str]]] = {}
        for fname, info in report["files"].items():
            rel = Path(fname).as_posix()
            lines: dict[int, list[str]] = {}
            for line, ctxs in info.get("contexts", {}).items():
                sels = {context_to_selector(c, ws) for c in ctxs if c}
                sels.discard(None)
                if sels:
                    lines[int(line)] = sorted(sels)
            result[rel] = lines
        return result


def save(test_map: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(test_map, indent=1, sort_keys=True), encoding="utf-8")


def load(path: Path) -> dict[str, dict[int, list[str]]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return {f: {int(k): v for k, v in lines.items()} for f, lines in raw.items()}
