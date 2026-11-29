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


def bug_difficulty(cand: Candidate) -> str:
    """Finding a one-token slip gets harder the more code there is to read."""
    if cand.body_lines <= 6:
        return "easy"
    if cand.body_lines <= 15:
        return "medium"
    return "hard"


def bug_report(cand: Candidate, target_name: str, target_version: str,
               fail_to_pass: list[str], pass_to_pass_count: int, level: str) -> str:
    """A bug ticket: symptoms and failing tests, never the faulty line."""
    kind = "method" if cand.kind == "method" else "function"
    lines = [
        f"# Fix a bug in `{cand.qualname}`",
        "",
        f"**Codebase:** {target_name} {target_version} · **File:** `{cand.file}` · "
        f"**Type:** fix bug · **Difficulty:** {level}",
        "",
        "## Bug report",
        "",
        f"After a recent change, the {kind} `{cand.qualname}` in `{cand.file}` no longer behaves "
        f"as documented. {len(fail_to_pass)} test(s) that exercise it now fail. The regression is "
        f"a small change somewhere inside `{cand.qualname}`; the rest of the codebase is correct.",
        "",
        "## Failing tests",
        "",
    ]
    lines += [f"- `{t}` ({_humanise(t)})" for t in fail_to_pass]
    lines += ["", "## Acceptance criteria", "",
              "- All the failing tests above pass.",
              f"- All other {pass_to_pass_count} tests in the suite keep passing.",
              f"- Only `{cand.file}` is changed; the tests are not edited.", ""]
    return "\n".join(lines)


def tests_requirement(cand: Candidate, target_name: str, target_version: str,
                      test_files: list[str], removed: int, mutants: int, starter_kills: int,
                      keep_docstring: bool) -> str:
    """A write-the-tests ticket: what to cover and how it will be graded."""
    kind = "method" if cand.kind == "method" else "function"
    lines = [
        f"# Write tests for `{cand.qualname}`",
        "",
        f"**Codebase:** {target_name} {target_version} · **File under test:** `{cand.file}` · "
        "**Type:** write tests",
        "",
        "## Background",
        "",
        f"The tests that covered the {kind} `{cand.qualname}` have been deleted from "
        + ", ".join(f"`{f}`" for f in test_files) + f" ({removed} test case(s)). "
        "Write new tests for it. Put them in those files or in a new file under the tests folder.",
        "",
        "## Signature",
        "",
        "```python",
        cand.signature.strip("\n"),
        "```",
        "",
    ]
    if keep_docstring and cand.docstring:
        lines += ["## Documented behaviour", "", *("> " + l if l else ">" for l in cand.docstring.splitlines()), ""]
    lines += [
        "## How this is graded",
        "",
        "- Your tests, and the rest of the suite, must pass on the current code.",
        f"- They are then run against {mutants} hidden faulty versions of `{cand.qualname}`, each "
        "with one small bug. A version counts as caught if at least one test fails.",
        f"- The remaining suite already catches {starter_kills} of the {mutants}. Your score is the "
        f"number caught with your tests added; the task is solved at {mutants} of {mutants}.",
        "- Only add or change test files. Do not change the code under test.",
        "",
    ]
    return "\n".join(lines)


# --- LLM-written requirements -------------------------------------------------

import ast as _ast
from pathlib import Path as _Path

SYSTEM_PROMPT = (
    "You are a senior engineer writing a ticket for a teammate. You describe WHAT a piece of "
    "code must do, never HOW. You never include code, pseudo-code, or the names of internal "
    "local variables. Write in plain, precise English."
)

PROMPT = """A function in the {target} codebase ({version}) has been removed and must be re-implemented.
Write the requirement ticket a developer would receive.

File: {file}
Signature:
```python
{signature}
```
{doc_part}
For your understanding only (DO NOT copy, quote or paraphrase it line by line), this is the removed implementation:
```python
{body}
```

These tests check the behaviour:
```python
{tests}
```

Write the ticket in Markdown with exactly these sections:
## Summary  (1-2 sentences: what the {kind} does and why it matters to users of the library)
## Required behaviour  (bullet list of observable behaviours, inputs, outputs, return values)
## Edge cases  (bullet list: empty inputs, missing items, errors raised, etc.)

Rules: no code blocks, no implementation steps, no more than 250 words. Do not add a title.
"""


def removed_body(source: str, cand: Candidate) -> str:
    lines = source.splitlines()
    return "\n".join(lines[cand.keep_until:cand.end_line])


def test_sources(root: _Path, nodeids: list[str], limit: int = 4, max_chars: int = 3500) -> str:
    """Source of up to ``limit`` distinct test functions behind the given node ids."""
    seen, chunks = set(), []
    for nid in nodeids:
        parts = nid.split("[")[0].split("::")
        key = tuple(parts)
        if key in seen or len(parts) < 2:
            continue
        seen.add(key)
        path = root / parts[0]
        try:
            text = path.read_text(encoding="utf-8")
            tree = _ast.parse(text)
        except (OSError, SyntaxError):
            continue
        nodes = tree.body
        node = None
        for name in parts[1:]:
            node = next((n for n in nodes if getattr(n, "name", None) == name), None)
            if node is None:
                break
            nodes = getattr(node, "body", [])
        if node is not None:
            chunks.append(_ast.get_source_segment(text, node) or "")
        if len(chunks) >= limit:
            break
    return "\n\n".join(chunks)[:max_chars]


def _norm_tokens(text: str) -> list[str]:
    return re.findall(r"[A-Za-z_][A-Za-z0-9_]*|\d+|==|!=|<=|>=|[-+*/%<>=()\[\]{}.,:]", text)


def leak_score(requirement: str, body: str, n: int = 6) -> float:
    """Share of the removed code's n-token shingles that appear in the requirement."""
    body_toks = _norm_tokens(body)
    req_toks = _norm_tokens(requirement)
    if len(body_toks) < n:
        return 0.0
    body_sh = {tuple(body_toks[i:i + n]) for i in range(len(body_toks) - n + 1)}
    req_sh = {tuple(req_toks[i:i + n]) for i in range(len(req_toks) - n + 1)}
    return len(body_sh & req_sh) / len(body_sh)


def has_verbatim_line(requirement: str, body: str, min_len: int = 25) -> bool:
    req = " ".join(requirement.split())
    for line in body.splitlines():
        s = " ".join(line.split())
        if len(s) >= min_len and not s.startswith("#") and s in req:
            return True
    return False


LEAK_THRESHOLD = 0.15


def check_leak(requirement: str, body: str) -> str | None:
    """Return a reason if the requirement gives the implementation away, else None."""
    if "```" in requirement:
        return "contains a code block"
    if has_verbatim_line(requirement, body):
        return "copies a line of the removed code"
    score = leak_score(requirement, body)
    if score > LEAK_THRESHOLD:
        return f"overlaps the removed code ({score:.0%} of 6-token sequences)"
    return None


def llm_requirement(llm, cand: Candidate, source: str, target_root: _Path, target_name: str,
                    target_version: str, fail_to_pass: list[str], pass_to_pass_count: int,
                    keep_docstring: bool, level: str) -> tuple[str, dict]:
    """Ask the LLM for the ticket body; fall back to the template if it leaks or fails.

    Returns (requirement markdown, info) where info records the source and any leak.
    """
    body = removed_body(source, cand)
    doc_part = (f'Docstring kept in the stub:\n"""\n{cand.docstring}\n"""\n'
                if keep_docstring and cand.docstring else "The stub has no docstring.\n")
    prompt = PROMPT.format(target=target_name, version=target_version, file=cand.file,
                           signature=cand.signature.strip("\n"), doc_part=doc_part, body=body,
                           tests=test_sources(target_root, fail_to_pass),
                           kind="method" if cand.kind == "method" else "function")
    info = {"requirement_source": "template", "leak_check": None}
    try:
        text = llm.generate(prompt, system=SYSTEM_PROMPT).strip()
    except Exception as e:  # network, quota, bad key: never stop the factory
        info["llm_error"] = str(e)[:200]
        return template_requirement(cand, target_name, target_version, fail_to_pass,
                                    pass_to_pass_count, keep_docstring, level), info
    leak = check_leak(text, body)
    info["leak_score"] = round(leak_score(text, body), 3)
    if leak:
        info["leak_check"] = f"rejected: {leak}"
        return template_requirement(cand, target_name, target_version, fail_to_pass,
                                    pass_to_pass_count, keep_docstring, level), info
    info["requirement_source"] = f"llm:{getattr(llm, 'model', 'unknown')}"
    info["leak_check"] = "passed"
    kind = "method" if cand.kind == "method" else "function"
    head = [
        f"# Implement `{cand.qualname}`", "",
        f"**Codebase:** {target_name} {target_version} · **File:** `{cand.file}` · "
        f"**Type:** implement feature · **Difficulty:** {level}", "",
        f"The {kind} `{cand.qualname}` currently raises `NotImplementedError`.", "",
        "## Signature", "", "```python", cand.signature.strip("\n"), "```", "", "",
    ]
    tail = ["", "## Acceptance criteria", "",
            f"These {len(fail_to_pass)} test(s) currently fail and must pass:", ""]
    tail += [f"- `{t}`" for t in fail_to_pass]
    tail += ["", f"All other {pass_to_pass_count} tests in the suite must keep passing. "
             f"Only change `{cand.file}`.", ""]
    return "\n".join(head) + text + "\n" + "\n".join(tail), info
