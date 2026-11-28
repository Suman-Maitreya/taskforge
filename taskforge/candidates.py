"""Finding functions and methods in a target that can be cut out as tasks."""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, field
from pathlib import Path

SKIP_DECORATORS = {"abstractmethod", "overload"}


@dataclass
class Candidate:
    file: str              # path relative to the target root
    qualname: str          # e.g. "Table.update_multiple"
    kind: str              # "function" or "method"
    def_line: int          # line of the ``def`` (after decorators)
    keep_until: int        # last line kept: end of signature, or of the docstring
    doc_start: int         # first line of the docstring (0 if none)
    end_line: int          # last line of the function
    indent: str            # body indentation
    docstring: str
    signature: str         # source of the decorators + def line(s)
    body_lines: int        # number of implementation lines removed
    tests: list[str] = field(default_factory=list)  # selectors that execute the body

    @property
    def id_slug(self) -> str:
        stem = Path(self.file).stem
        return f"{stem}.{self.qualname}"

    def to_dict(self) -> dict:
        return asdict(self)


def _decorator_names(node: ast.AST) -> set[str]:
    names = set()
    for d in getattr(node, "decorator_list", []):
        target = d.func if isinstance(d, ast.Call) else d
        if isinstance(target, ast.Attribute):
            names.add(target.attr)
        elif isinstance(target, ast.Name):
            names.add(target.id)
    return names


def _functions(tree: ast.Module):
    """Yield (qualname, kind, node) for top-level functions and methods of top-level classes."""
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield node.name, "function", node
        elif isinstance(node, ast.ClassDef):
            for sub in node.body:
                if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    yield f"{node.name}.{sub.name}", "method", sub


def find_candidates(root: Path, files: list[str], test_map: dict[str, dict[int, list[str]]],
                    min_body_lines: int = 3, max_tests: int = 60) -> tuple[list[Candidate], list[dict]]:
    """Return (candidates, rejected) where rejected rows say why a function was skipped."""
    cands: list[Candidate] = []
    rejected: list[dict] = []
    for rel in files:
        text = (root / rel).read_text(encoding="utf-8")
        lines = text.splitlines()
        tree = ast.parse(text)
        cov = test_map.get(rel, {})
        for qualname, kind, node in _functions(tree):
            row = {"file": rel, "qualname": qualname}
            body = node.body
            has_doc = (isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant)
                       and isinstance(body[0].value.value, str))
            impl = body[1:] if has_doc else body
            if _decorator_names(node) & SKIP_DECORATORS:
                rejected.append({**row, "reason": "abstract or overload stub"})
                continue
            if not impl or impl[0].lineno == node.lineno:
                rejected.append({**row, "reason": "no separate implementation lines"})
                continue
            keep_until = body[0].end_lineno if has_doc else impl[0].lineno - 1
            start, end = keep_until + 1, node.end_lineno
            body_lines = sum(1 for i in range(start, end + 1) if lines[i - 1].strip()
                             and not lines[i - 1].strip().startswith("#"))
            if body_lines < min_body_lines:
                rejected.append({**row, "reason": f"too small ({body_lines} lines)"})
                continue
            tests = sorted({s for ln in range(start, end + 1) for s in cov.get(ln, [])})
            if not tests:
                rejected.append({**row, "reason": "no test executes it"})
                continue
            if len(tests) > max_tests:
                rejected.append({**row, "reason": f"core code: {len(tests)} tests depend on it"})
                continue
            first = node.decorator_list[0].lineno if node.decorator_list else node.lineno
            cands.append(Candidate(
                file=rel, qualname=qualname, kind=kind, def_line=node.lineno,
                keep_until=keep_until, doc_start=body[0].lineno if has_doc else 0,
                end_line=end,
                indent=" " * impl[0].col_offset,
                docstring=ast.get_docstring(node) or "",
                signature="\n".join(lines[first - 1:(body[0].lineno - 1) if has_doc else keep_until]),
                body_lines=body_lines, tests=tests,
            ))
    return cands, rejected
