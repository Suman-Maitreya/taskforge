"""The repository a factory run works on, pinned to one commit."""
from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Area:
    id: str
    files: list[str]
    focus: str


@dataclass
class RepoSpec:
    name: str
    url: str
    tag: str
    commit: str
    license: str
    package_dir: str
    tests: str
    docker_base: str
    install: str
    pythonpath: list[str] = field(default_factory=list)
    areas: list[Area] = field(default_factory=list)
    language: str = "python"

    @classmethod
    def load(cls, path: str | Path) -> "RepoSpec":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        data["areas"] = [Area(**a) for a in data.get("areas", [])]
        return cls(**data)


def git(args: list[str], cwd: Path, check: bool = True) -> str:
    proc = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {proc.stderr.strip()[:300]}")
    return proc.stdout


def checkout(spec: RepoSpec, root: Path) -> Path:
    """Clone the repository into ``root`` (once) and check out the pinned commit, clean."""
    if not (root / ".git").is_dir():
        root.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "--quiet", spec.url, str(root)], check=True)
    head = git(["rev-parse", "HEAD"], root).strip()
    if head != spec.commit:
        git(["fetch", "--quiet", "--tags", "origin"], root, check=False)
        git(["checkout", "--quiet", "--force", spec.commit], root)
    git(["clean", "-fdq", "-e", ".venv"], root)
    git(["checkout", "--quiet", "--", "."], root)
    if git(["rev-parse", "HEAD"], root).strip() != spec.commit:
        raise RuntimeError(f"could not check out {spec.commit}")
    return root


def test_python(spec: RepoSpec, root: Path, venv_dir: Path) -> str:
    """A virtual environment with the repository installed (editable) and pytest.

    Its own metadata must be installed: click's tests read importlib.metadata.version("click"),
    so putting src/ on the path is not enough."""
    import os
    import sys
    venv_dir = Path(venv_dir).resolve()  # tests run with another cwd, so the path must be absolute
    py = venv_dir / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    marker = venv_dir / f".installed-{spec.commit[:12]}"
    if not py.is_file() or not marker.is_file():
        if not py.is_file():  # missing or half-built: start again
            marker.unlink(missing_ok=True)
            subprocess.run([sys.executable, "-m", "venv", "--clear", str(venv_dir)], check=True)
        pip = [str(py), "-m", "pip", "install", "-q", "--disable-pip-version-check"]
        subprocess.run(pip + ["-e", str(root), "pytest==8.4.1"], check=True)
        marker.write_text(spec.commit)
    return str(py)


def defined_names(source: str) -> set[str]:
    """Names a module defines: functions and classes, and qualified ``Owner.name`` entries for
    every parameter, method and attribute (``self.x = ...`` or a class-level annotation)."""
    import ast
    out: set[str] = set()
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return out

    def params(fn) -> list[str]:
        a = fn.args
        return [x.arg for x in a.posonlyargs + a.args + a.kwonlyargs] + \
            [x.arg for x in (a.vararg, a.kwarg) if x]

    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            out.add(node.name)
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    out.add(f"{node.name}.{item.name}")
                    if item.name == "__init__":
                        out.update(f"{node.name}.{p}" for p in params(item))
                elif isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
                    out.add(f"{node.name}.{item.target.id}")
                elif isinstance(item, ast.Assign):
                    out.update(f"{node.name}.{t.id}" for t in item.targets if isinstance(t, ast.Name))
            for sub in ast.walk(node):
                if isinstance(sub, (ast.Assign, ast.AnnAssign)):
                    targets = sub.targets if isinstance(sub, ast.Assign) else [sub.target]
                    for t in targets:
                        if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and t.value.id == "self":
                            out.add(f"{node.name}.{t.attr}")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out.add(node.name)
            out.update(f"{node.name}.{p}" for p in params(node))
    return out


def exists_upstream(root: Path, names: list[str], package_dir: str,
                    refs: tuple[str, ...] = ("HEAD", "origin/HEAD")) -> list[str]:
    """New names from a feature spec that the package already defines, at the base commit
    or on the upstream default branch. ``click.Path.suffixes`` and ``Path(suffixes=...)``
    are both read as ``Path.suffixes``."""
    import re
    wanted = set()
    for n in names:
        n = re.sub(r"\(.*?=.*?\)", lambda m: "." + m.group(0)[1:].split("=")[0], n)  # Path(x=1) -> Path.x
        n = re.sub(r"[()\[\]]", "", n).strip()
        parts = [p for p in n.split(".") if p and p != "click"]
        if parts:
            wanted.add(".".join(parts[-2:]))
    found = []
    for ref in refs:
        listing = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref, "--", package_dir],
                                 cwd=root, capture_output=True, text=True).stdout.split()
        defined: set[str] = set()
        for rel in listing:
            if rel.endswith(".py"):
                src = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=root, capture_output=True,
                                     text=True).stdout
                defined |= defined_names(src)
        found += [f"{w} ({ref})" for w in sorted(wanted) if w in defined and f"{w} (HEAD)" not in found]
    return found
