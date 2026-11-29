"""Injecting a small, realistic bug into a candidate's body (for fix-the-bug tasks).

Mutations work on tokens, so the rest of the file keeps its exact formatting and
the bug is a one-token change, like a real slip: ``<`` written as ``<=``,
``and`` as ``or``, an off-by-one constant, a dropped ``not``.
"""
from __future__ import annotations

import ast
import io
import tokenize
from dataclasses import dataclass

from .candidates import Candidate

# operator -> replacement, with a short human description for the task metadata
_SWAPS = {
    "<": ("<=", "comparison"), "<=": ("<", "comparison"),
    ">": (">=", "comparison"), ">=": (">", "comparison"),
    "==": ("!=", "comparison"), "!=": ("==", "comparison"),
    "and": ("or", "boolean"), "or": ("and", "boolean"),
    "+": ("-", "arithmetic"), "-": ("+", "arithmetic"),
    "*": ("//", "arithmetic"),
    "True": ("False", "constant"), "False": ("True", "constant"),
    "is": ("is not", "identity"),
    "in": ("not in", "membership"),
}


@dataclass
class Mutation:
    line: int        # 1-based line in the file
    col: int
    old: str
    new: str
    operator: str    # comparison / boolean / arithmetic / constant / identity / membership / negation / off_by_one

    @property
    def label(self) -> str:
        return f"{self.operator}@{self.line}"


def _body_tokens(text: str, cand: Candidate):
    """Tokens of the candidate's implementation (after the docstring, before the next def)."""
    toks = list(tokenize.generate_tokens(io.StringIO(text).readline))
    first, last = cand.keep_until + 1, cand.end_line
    return [t for t in toks if first <= t.start[0] <= last and t.start[0] == t.end[0]]


def find_mutations(text: str, cand: Candidate) -> list[Mutation]:
    """All single-token mutations of the body that still compile."""
    body = _body_tokens(text, cand)
    out: list[Mutation] = []
    for i, t in enumerate(body):
        s = t.string
        nxt = body[i + 1].string if i + 1 < len(body) else ""
        prev = body[i - 1].string if i else ""
        same_line_before = [b.string for b in body[:i] if b.start[0] == t.start[0]]
        if s == "is" and nxt == "not":
            out.append(Mutation(t.start[0], t.start[1], "is not", "is", "identity"))
        elif s == "not" and nxt == "in":
            out.append(Mutation(t.start[0], t.start[1], "not in", "in", "membership"))
        elif s == "in" and (prev == "not" or "for" in same_line_before):
            continue  # part of "not in", or a for-loop / comprehension
        elif s == "not" and prev != "is":
            out.append(Mutation(t.start[0], t.start[1], "not ", "", "negation"))
        elif s in _SWAPS and t.type in (tokenize.OP, tokenize.NAME):
            new, op = _SWAPS[s]
            out.append(Mutation(t.start[0], t.start[1], s, new, op))
        elif t.type == tokenize.NUMBER and s.isdigit():
            out.append(Mutation(t.start[0], t.start[1], s, str(int(s) + 1), "off_by_one"))
    good = []
    for m in out:
        try:
            mutated = apply_mutation(text, m)
        except ValueError:
            continue
        if mutated == text:
            continue
        try:
            ast.parse(mutated)
        except SyntaxError:
            continue
        good.append(m)
    return good


def apply_mutation(text: str, m: Mutation) -> str:
    lines = text.splitlines(keepends=True)
    line = lines[m.line - 1]
    if not line[m.col:].startswith(m.old):
        raise ValueError("mutation does not match the source")
    lines[m.line - 1] = line[:m.col] + m.new + line[m.col + len(m.old):]
    return "".join(lines)
