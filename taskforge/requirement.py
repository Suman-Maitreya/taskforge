"""Writing the human-readable requirement for a task.

The template writer needs no network and is always available. An LLM writer
can replace it later; the template stays as the offline fallback.
"""
from __future__ import annotations

import re

from .candidates import Candidate


def _humanise(nodeid: str) -> str:
    name = nodeid.split("::")[-1]
    name = re.sub(r"\[.*\]$", "", name)
    name = re.sub(r"^test_?", "", name)
    return name.replace("_", " ").strip() or nodeid


def difficulty(cand: Candidate, keep_docstring: bool) -> str:
    score = cand.body_lines + (0 if keep_docstring and cand.docstring else 8)
    if score <= 8:
        return "easy"
    if score <= 20:
        return "medium"
    return "hard"


def template_requirement(cand: Candidate, target_name: str, target_version: str,
                         fail_to_pass: list[str], pass_to_pass_count: int,
                         keep_docstring: bool, level: str) -> str:
    kind = "method" if cand.kind == "method" else "function"
    lines = [
        f"# Implement `{cand.qualname}`",
        "",
        f"**Codebase:** {target_name} {target_version} · **File:** `{cand.file}` · "
        f"**Type:** implement feature · **Difficulty:** {level}",
        "",
        "## Background",
        "",
        f"The {kind} `{cand.qualname}` in `{cand.file}` has been stubbed out and currently raises "
        "`NotImplementedError`. Implement it so the behaviour described below works again.",
        "",
        "## Signature",
        "",
        "```python",
        cand.signature.strip("\n"),
        "```",
        "",
    ]
    if keep_docstring and cand.docstring:
        lines += ["## Expected behaviour", "", "The docstring in the stub describes the contract:", "",
                  *("> " + l if l else ">" for l in cand.docstring.splitlines()), ""]
    else:
        lines += ["## Expected behaviour", "",
                  "No docstring is provided. Work out the expected behaviour from how the rest of the "
                  "codebase uses this " + kind + " and from the acceptance tests below.", ""]
    lines += ["## Acceptance criteria", "",
              f"These {len(fail_to_pass)} test(s) currently fail and must pass:", ""]
    lines += [f"- `{t}` ({_humanise(t)})" for t in fail_to_pass]
    lines += ["", f"All other {pass_to_pass_count} tests in the suite must keep passing. "
              f"Only change `{cand.file}`.", ""]
    return "\n".join(lines)
