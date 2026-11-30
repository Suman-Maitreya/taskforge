"""The LLM steps: propose features, implement them with tests, repair, write the instruction.

Every call goes through the cached client in ``taskforge.llm``, so a rerun with the
same inputs replays the same answers without a network call or an API key.
"""
from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path

from .repo import Area, RepoSpec

MAX_SOURCE_CHARS = 180_000

SYSTEM_PROPOSE = (
    "You are a senior maintainer of a popular open-source Python library. You write realistic, "
    "well-scoped feature requests of the kind users open as GitHub issues. You answer with JSON only."
)
SYSTEM_IMPLEMENT = (
    "You are an expert Python developer contributing a feature to an open-source library. "
    "You make minimal, idiomatic changes that match the surrounding code style, and you write "
    "precise pytest tests. You answer with JSON only."
)
SYSTEM_INSTRUCTION = (
    "You write clear feature specifications for software engineers. You describe behaviour, "
    "never implementation code."
)

TEST_PATH = "tests/test_taskforge_feature.py"


@dataclass
class FeatureSpec:
    slug: str
    title: str
    summary: str
    behaviour: list[str]
    new_names: list[str]
    files: list[str]
    area: str = ""
    difficulty: str = "medium"

    @classmethod
    def from_json(cls, d: dict, area: str) -> "FeatureSpec":
        slug = re.sub(r"[^a-z0-9]+", "-", str(d.get("slug") or d.get("title", "")).lower()).strip("-")
        return cls(slug=slug[:48] or "feature", title=str(d["title"]).strip(),
                   summary=str(d.get("summary", "")).strip(),
                   behaviour=[str(b).strip() for b in d.get("behaviour", []) if str(b).strip()],
                   new_names=[str(n).strip() for n in d.get("new_names", []) if str(n).strip()],
                   files=[str(f).strip().lstrip("./") for f in d.get("files", [])],
                   area=area, difficulty=str(d.get("difficulty", "medium")).lower())

    def as_dict(self) -> dict:
        return asdict(self)


@dataclass
class Implementation:
    edits: list[dict]
    test_module: str
    notes: str = ""
    raw: dict = field(default_factory=dict)


def extract_json(text: str):
    """Parse a JSON answer, tolerating a ```json fence or text around it."""
    text = text.strip()
    fence = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if fence:
        text = fence.group(1).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = min([i for i in (text.find("{"), text.find("[")) if i >= 0], default=-1)
        if start < 0:
            raise
        end = max(text.rfind("}"), text.rfind("]"))
        return json.loads(text[start:end + 1])


def area_sources(root: Path, files: list[str], limit: int = MAX_SOURCE_CHARS) -> str:
    parts, used = [], 0
    for rel in files:
        text = (root / rel).read_text(encoding="utf-8")
        if used + len(text) > limit:
            text = text[: max(0, limit - used)] + "\n# ... (truncated)\n"
        parts.append(f"=== FILE: {rel} ===\n{text}")
        used += len(text)
        if used >= limit:
            break
    return "\n\n".join(parts)


def propose(llm, spec: RepoSpec, root: Path, area: Area, taken: list[str], n: int = 3) -> list[FeatureSpec]:
    avoid = "\n".join(f"- {t}" for t in taken) or "- (none yet)"
    prompt = f"""Repository: {spec.name} {spec.tag} ({spec.url}), Python, tests with pytest.

Area to work on: {area.focus}
Relevant source files:

{area_sources(root, area.files)}

Propose {n} different NEW features for this area. Each must be:
- genuinely new behaviour: it must not already exist in the code above (check carefully);
- realistic: something a real user of {spec.name} could plausibly ask for;
- backwards compatible: existing behaviour and all existing tests stay unchanged when the
  feature is not used;
- small to medium: about 15 to 120 lines of library code, only in these files: {", ".join(area.files)};
- deterministic and testable with pytest and click.testing.CliRunner, with no network,
  no real terminal, no sleeping and no environment-specific behaviour;
- clearly different from each other and from these features already chosen:
{avoid}

Return a JSON list. Each item:
{{"slug": "short-kebab-case-id",
  "title": "imperative title, like a GitHub issue",
  "summary": "two sentences: the user need and the new behaviour",
  "behaviour": ["precise, testable rule 1", "rule 2", "... (3 to 6 rules, including exact names, defaults and exact error or output text)"],
  "new_names": ["every new identifier, qualified by its owner: Owner.param for a new parameter or attribute (e.g. Path.suffixes), function_name for a new function"],
  "files": ["files to change"],
  "difficulty": "easy|medium|hard"}}"""
    data = extract_json(llm.generate(prompt, SYSTEM_PROPOSE, max_tokens=8192, json_mode=True))
    if isinstance(data, dict):
        data = data.get("features") or [data]
    return [FeatureSpec.from_json(d, area.id) for d in data if isinstance(d, dict) and d.get("title")]


_IMPLEMENT_RULES = f"""Return JSON:
{{"edits": [{{"file": "path/to/file.py", "find": "exact text copied from the current file", "replace": "new text"}}],
  "test_module": "complete source of a new pytest module",
  "notes": "one sentence on the approach"}}

Rules for edits:
- "find" must be copied exactly from the file shown (including indentation) and must occur
  exactly once in it; include enough surrounding lines to be unique. Keep edits small.
- Change only library files under src/. Do not change existing tests.
- Keep every existing behaviour and public signature working (new parameters go last, with
  defaults that keep the old behaviour). Follow the file's style, type hints and docstrings.

Rules for the test module (it is saved as {TEST_PATH}):
- 4 to 10 focused tests using pytest and click.testing.CliRunner where useful; import click normally.
- Cover every behaviour rule, including exact messages, plus at least one test showing the
  default behaviour is unchanged.
- At least 3 tests must FAIL on the current code (because the feature does not exist yet)
  and every test must PASS once the feature is implemented.
- Deterministic: no network, no sleeping, no real terminal, no dependence on the platform.
- The suite runs with warnings turned into errors, so do not trigger warnings."""


def implement(llm, spec: RepoSpec, root: Path, feat: FeatureSpec) -> Implementation:
    files = [f for f in feat.files if (root / f).is_file()] or ["src/click/core.py"]
    prompt = f"""Repository: {spec.name} {spec.tag}. Implement this feature.

Feature: {feat.title}
{feat.summary}
Behaviour:
{chr(10).join("- " + b for b in feat.behaviour)}

Current source of the files to change:

{area_sources(root, files)}

{_IMPLEMENT_RULES}"""
    return _parse_impl(llm.generate(prompt, SYSTEM_IMPLEMENT, max_tokens=16384, json_mode=True))


def repair(llm, spec: RepoSpec, root: Path, feat: FeatureSpec, impl: Implementation, problem: str) -> Implementation:
    files = [f for f in feat.files if (root / f).is_file()] or ["src/click/core.py"]
    prompt = f"""Repository: {spec.name} {spec.tag}. A previous attempt to implement this feature failed validation.

Feature: {feat.title}
{feat.summary}
Behaviour:
{chr(10).join("- " + b for b in feat.behaviour)}

Original source of the files to change (edits apply to this text):

{area_sources(root, files)}

Previous attempt:
{json.dumps({"edits": impl.edits, "test_module": impl.test_module}, indent=1)[:60000]}

What went wrong:
{problem[:6000]}

Fix the problem and return the complete corrected attempt (all edits, against the ORIGINAL
source above, and the whole test module).

{_IMPLEMENT_RULES}"""
    return _parse_impl(llm.generate(prompt, SYSTEM_IMPLEMENT, max_tokens=16384, json_mode=True))


def _parse_impl(text: str) -> Implementation:
    data = extract_json(text)
    if not isinstance(data, dict):
        raise ValueError("implementation answer is not a JSON object")
    return Implementation(edits=list(data.get("edits", [])), test_module=str(data.get("test_module", "")),
                          notes=str(data.get("notes", "")), raw=data)


def write_instruction(llm, spec: RepoSpec, feat: FeatureSpec, test_module: str) -> str:
    prompt = f"""Write the task description an engineer (or AI coding agent) will receive to implement
this feature in {spec.name} {spec.tag}. The engineer sees the repository but not the tests below.

Feature: {feat.title}
{feat.summary}
Behaviour:
{chr(10).join("- " + b for b in feat.behaviour)}

Hidden tests that will grade the work:
```python
{test_module}
```

Requirements for the description:
- Markdown. Start with "# " and the title, then a short paragraph on the user need.
- A "## Behaviour" section listing every rule the hidden tests check, with exact parameter
  names, defaults, return values and exact message text, so a correct implementation passes.
- A "## Constraints" section: existing behaviour and tests must keep working; no new dependencies.
- Do NOT include implementation code, file contents, diffs or the tests themselves. Small
  usage examples (a call or a command line and its expected output) are fine.
- 150 to 450 words."""
    text = llm.generate(prompt, SYSTEM_INSTRUCTION, max_tokens=4096).strip()
    fence = re.fullmatch(r"```(?:markdown|md)?\s*(.*?)```", text, re.S)
    return (fence.group(1) if fence else text).strip() + "\n"


def template_instruction(spec: RepoSpec, feat: FeatureSpec) -> str:
    rules = "\n".join(f"- {b}" for b in feat.behaviour)
    return (f"# {feat.title}\n\n{feat.summary}\n\n## Behaviour\n\n{rules}\n\n## Constraints\n\n"
            f"- Existing behaviour of {spec.name} and all existing tests must keep working.\n"
            f"- Do not add new dependencies.\n")
