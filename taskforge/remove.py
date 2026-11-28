"""Cutting a candidate's implementation out of its source file."""
from __future__ import annotations

from .candidates import Candidate


def stub_source(text: str, cand: Candidate, keep_docstring: bool = True) -> str:
    """Return ``text`` with the candidate's body replaced by ``raise NotImplementedError``."""
    lines = text.splitlines(keepends=True)
    if keep_docstring or not cand.doc_start:
        head = lines[:cand.keep_until]
    else:
        head = lines[:cand.doc_start - 1]
    stub = f'{cand.indent}raise NotImplementedError("TODO: implement {cand.qualname}")\n'
    return "".join(head) + stub + "".join(lines[cand.end_line:])
