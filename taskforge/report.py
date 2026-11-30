"""One self-contained HTML page of evidence for a build: what was made, how each task
was validated, what was rejected and why, and the hash that proves a rerun matches."""
from __future__ import annotations

import html
import json
from collections import Counter
from pathlib import Path

from .manifest import build_manifest

TYPE_LABEL = {"implement_feature": "Implement feature", "fix_bug": "Fix bug",
              "write_tests": "Write tests"}
TYPE_KEY = {"implement_feature": "impl", "fix_bug": "bug", "write_tests": "tests"}


def _e(x) -> str:
    return html.escape(str(x), quote=True)


def _load_tasks(out: Path) -> list[dict]:
    tasks = []
    for d in sorted((out / "tasks").iterdir()):
        if not (d / "task.json").is_file():
            continue
        t = json.loads((d / "task.json").read_text(encoding="utf-8"))
        t["_dir"] = d
        tasks.append(t)
    return tasks


def _evidence(t: dict) -> str:
    v = t.get("validation", {})
    if t["type"] == "write_tests":
        n = len(t["mutants"])
        return (f"reference passes {v['reference_passes']}/{v['reference_runs']}; "
                f"reference catches {v['mutants_caught_by_reference']}/{n} hidden bugs; "
                f"rest of suite catches {v['mutants_caught_without_removed_tests']}/{n}")
    f2p = len(t["FAIL_TO_PASS"])
    what = "bug" if t["type"] == "fix_bug" else "stub"
    return (f"{what} fails {f2p} test(s) on {v['starter_runs']}/{v['starter_runs']} runs; "
            f"reference passes {v['reference_passes']}/{v['reference_runs']}; "
            f"{v['collateral_failures']} unrelated failures")


def _bars(counter: Counter, total: int | None = None) -> str:
    total = total or max(counter.values() or [1])
    rows = []
    for k, n in counter.most_common():
        pct = 100 * n / total
        rows.append(f'<div class="bar"><span class="bl">{_e(k)}</span>'
                    f'<span class="bt"><span class="bf" style="width:{pct:.1f}%"></span></span>'
                    f'<span class="bn">{n}</span></div>')
    return "".join(rows)


def _reasons(rows: list[dict]) -> Counter:
    c = Counter()
    for r in rows:
        if not r["accepted"]:
            reason = r["reason"]
            for word in ("too many tests to remove", "tests spread over", "only"):
                if reason.startswith(word):
                    reason = {"only": "fewer than 2 catchable hidden bugs"}.get(word, word)
            c[reason] += 1
    return c


def render(out_dir: str, compare: str | None = None) -> str:
    out = Path(out_dir)
    summary = json.loads((out / "summary.json").read_text(encoding="utf-8"))
    tasks = _load_tasks(out)
    man = build_manifest(out)
    tgt = summary["target"]
    by_type = Counter(t["type"] for t in tasks)
    base = summary["baseline"]

    cmp_html = ""
    if compare:
        other = build_manifest(Path(compare))
        same = other["digest"] == man["digest"]
        diff = sorted(k for k in set(man["files"]) | set(other["files"])
                      if man["files"].get(k) != other["files"].get(k))
        cmp_html = (f'<p class="{"ok" if same else "bad"}">Compared with a separate run in <code>{_e(Path(compare).name)}</code>: '
                    + ("identical, every file has the same SHA-256." if same else
                       f"{len(diff)} file(s) differ, e.g. <code>{_e(diff[0])}</code>.") + "</p>")

    funnels = []
    stages = [("Implement feature", summary.get("candidates_validated", [])),
              ("Fix bug", summary.get("bug_candidates_validated", [])),
              ("Write tests", summary.get("test_candidates_validated", []))]
    for label, rows in stages:
        if not rows:
            continue
        kept = sum(r["accepted"] for r in rows)
        funnels.append(f'<div class="card"><h3>{label}</h3><p class="big">{kept}'
                       f'<small> of {len(rows)} kept</small></p>'
                       f'<h4>Rejected because</h4>{_bars(_reasons(rows)) or "<p>nothing rejected</p>"}</div>')

    diff_counter = Counter(f'{TYPE_LABEL[t["type"]]}: {t["difficulty"]}' for t in tasks if "difficulty" in t)
    bug_ops = Counter(t["bug"]["operator"] for t in tasks if t["type"] == "fix_bug")
    mut_ops = Counter(m["operator"] for t in tasks if t["type"] == "write_tests" for m in t["mutants"])
    files = Counter(t["file"] for t in tasks)
    f2p_sizes = [len(t["FAIL_TO_PASS"]) for t in tasks if "FAIL_TO_PASS" in t]
    symbols = {t["symbol"] for t in tasks}

    rows = []
    for t in tasks:
        d = t["_dir"]
        req = (d / t["requirement_file"]).read_text(encoding="utf-8")
        sp = (d / t["starter_patch"]).read_text(encoding="utf-8")
        rp = (d / t["reference_patch"]).read_text(encoding="utf-8")
        tests = t.get("FAIL_TO_PASS") or t.get("removed_tests") or []
        src = t.get("requirement_source", "template")
        rows.append(
            f'<details class="task" data-type="{TYPE_KEY[t["type"]]}">'
            f'<summary><span class="tag {TYPE_KEY[t["type"]]}">{TYPE_LABEL[t["type"]]}</span>'
            f'<code>{_e(t["symbol"])}</code><span class="muted">{_e(t["file"])}</span>'
            f'<span class="muted">{_e(t.get("difficulty", ""))}</span>'
            f'<span class="ev">✓ {_e(_evidence(t))}</span></summary>'
            f'<div class="body"><p class="muted">id <code>{_e(t["id"])}</code> · requirement by '
            f'{_e(src)} · {len(tests)} test(s)</p>'
            f'<h4>Requirement</h4><pre class="req">{_e(req)}</pre>'
            f'<h4>Starting state (starter.patch)</h4><pre>{_e(sp)}</pre>'
            f'<h4>Reference solution (reference.patch)</h4><pre>{_e(rp)}</pre></div></details>')

    skipped = Counter(s["reason"].split(":")[0].split(" (")[0] for s in summary.get("functions_skipped", []))
    llm = sum(1 for t in tasks if str(t.get("requirement_source", "")).startswith("llm"))

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TaskForge evidence: {_e(tgt["name"])}</title>
<style>
:root {{ --bg:#fbfbfa; --fg:#1d1d1b; --muted:#6b6b66; --card:#fff; --line:#e4e3df;
  --accent:#2f6fde; --ok:#1f8a4c; --bad:#c0392b; --impl:#2f6fde; --bug:#c2591b; --tests:#7a4cc2; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#161615; --fg:#ecebe7; --muted:#a3a29c;
  --card:#1f1f1d; --line:#33322f; --accent:#79a6ff; --ok:#55c487; --bad:#ff7a6b;
  --impl:#79a6ff; --bug:#f0955a; --tests:#b593ff; }} }}
* {{ box-sizing:border-box }}
body {{ margin:0; background:var(--bg); color:var(--fg);
  font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif }}
main {{ max-width:1100px; margin:0 auto; padding:24px 16px 64px }}
h1 {{ font-size:26px; margin:0 0 4px }} h2 {{ font-size:19px; margin:36px 0 12px }}
h3 {{ font-size:15px; margin:0 0 6px }} h4 {{ font-size:13px; margin:14px 0 6px; color:var(--muted) }}
code,pre {{ font:12.5px/1.45 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace }}
pre {{ background:var(--bg); border:1px solid var(--line); border-radius:6px; padding:10px;
  overflow-x:auto; white-space:pre; max-height:360px }}
pre.req {{ white-space:pre-wrap }}
p code, summary code {{ overflow-wrap:anywhere }}
.task, .card {{ min-width:0; overflow:hidden }}
.muted {{ color:var(--muted) }} .ok {{ color:var(--ok) }} .bad {{ color:var(--bad) }}
.kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:12px }}
.card {{ background:var(--card); border:1px solid var(--line); border-radius:10px; padding:14px }}
.big {{ font-size:30px; font-weight:650; margin:0 }} .big small {{ font-size:14px; color:var(--muted); font-weight:400 }}
.bar {{ display:grid; grid-template-columns:minmax(90px,45%) 1fr 32px; gap:8px; align-items:center;
  font-size:13px; margin:3px 0 }}
.bl {{ overflow:hidden; text-overflow:ellipsis; white-space:nowrap }}
.bt {{ background:var(--bg); border-radius:3px; height:10px; overflow:hidden }}
.bf {{ display:block; height:100%; background:var(--accent) }} .bn {{ text-align:right; color:var(--muted) }}
.task {{ background:var(--card); border:1px solid var(--line); border-radius:8px; margin:6px 0 }}
.task summary {{ cursor:pointer; padding:9px 12px; display:flex; flex-wrap:wrap; gap:6px 12px; align-items:center }}
.task .body {{ padding:0 12px 12px }}
.ev {{ color:var(--ok); font-size:13px; flex-basis:100% }}
.tag {{ font-size:12px; font-weight:600; padding:1px 8px; border-radius:99px; color:#fff }}
.tag.impl {{ background:var(--impl) }} .tag.bug {{ background:var(--bug) }} .tag.tests {{ background:var(--tests) }}
.filters button {{ font:inherit; font-size:13px; border:1px solid var(--line); background:var(--card);
  color:var(--fg); border-radius:99px; padding:3px 12px; margin:0 6px 6px 0; cursor:pointer }}
.filters button[aria-pressed=true] {{ border-color:var(--accent); color:var(--accent) }}
table {{ border-collapse:collapse; font-size:13px }} td {{ padding:3px 12px 3px 0; vertical-align:top }}
</style></head><body><main>
<h1>TaskForge evidence report</h1>
<p class="muted">Target <b>{_e(tgt["name"])} {_e(tgt["version"])}</b> · seed {summary["seed"]} ·
TaskForge {_e(summary["taskforge_version"])} · requirements: {_e(summary["requirements"])}</p>

<div class="kpis">
  <div class="card"><p class="big">{len(tasks)}</p><p class="muted">validated tasks</p></div>
  <div class="card"><p class="big">{by_type.get("implement_feature", 0)}</p><p class="muted">implement feature</p></div>
  <div class="card"><p class="big">{by_type.get("fix_bug", 0)}</p><p class="muted">fix bug</p></div>
  <div class="card"><p class="big">{by_type.get("write_tests", 0)}</p><p class="muted">write tests</p></div>
</div>

<h2>How every task was checked</h2>
<div class="card"><table>
<tr><td><b>Baseline</b></td><td>Full suite run {base["runs"]} times: {base["stable_tests"]} tests passed every time,
{len(base["flaky_tests"])} flaky and {len(base["failing_in_environment"])} failing here (both excluded).</td></tr>
<tr><td><b>Implement / fix bug</b></td><td>The starting state (stub or one-token bug) must fail the same tests on
2 of 2 runs, only tests linked to that function may fail, the reference patch must restore the original byte for
byte, and the restored code must pass all tests 3 of 3 times.</td></tr>
<tr><td><b>Write tests</b></td><td>With the function's tests deleted the rest of the suite must still pass and must
miss at least one of up to 4 hidden bugs; the deleted tests put back must pass 3 of 3 times and catch every hidden bug.</td></tr>
<tr><td><b>Requirements</b></td><td>{llm} of {len(tasks)} written by an LLM and checked for leaks of the solution
(no code blocks, no copied lines, under 15% shared 6-token sequences); the rest from templates.</td></tr>
</table></div>

<h2>What was kept and what was rejected</h2>
<div class="grid">{"".join(funnels)}
<div class="card"><h3>Functions never considered</h3>{_bars(skipped)}</div></div>

<h2>Variety</h2>
<div class="grid">
<div class="card"><h3>Spread</h3><p>{len(symbols)} different functions in {len(files)} files.
Failing tests per implement/fix task: {min(f2p_sizes, default=0)} to {max(f2p_sizes, default=0)}.</p>
<h4>Tasks per file</h4>{_bars(files)}</div>
<div class="card"><h3>Difficulty</h3>{_bars(diff_counter)}</div>
<div class="card"><h3>Injected bug kinds</h3>{_bars(bug_ops) or "<p>none</p>"}
<h4>Hidden bugs in write-tests tasks</h4>{_bars(mut_ops) or "<p>none</p>"}</div>
</div>

<h2>Repeatability</h2>
<div class="card"><p>SHA-256 over every task file (line endings normalised):</p>
<p><code>{man["digest"]}</code></p>
<p class="muted">Rerun <code>python -m taskforge build --target targets/{_e(tgt["name"])} --seed {summary["seed"]}</code>
and compare with <code>python -m taskforge report OUT --compare {_e(out.as_posix())}</code>. Same seed and
target, same digest.</p>{cmp_html}</div>

<h2>All {len(tasks)} tasks</h2>
<div class="filters" role="group" aria-label="Filter by type">
<button aria-pressed="true" data-f="all">All</button><button aria-pressed="false" data-f="impl">Implement feature</button><button aria-pressed="false" data-f="bug">Fix bug</button><button aria-pressed="false" data-f="tests">Write tests</button></div>
{"".join(rows)}
</main>
<script>
document.querySelectorAll(".filters button").forEach(b => b.addEventListener("click", () => {{
  document.querySelectorAll(".filters button").forEach(x => x.setAttribute("aria-pressed", x === b));
  document.querySelectorAll(".task").forEach(t => t.hidden = b.dataset.f !== "all" && t.dataset.type !== b.dataset.f);
}}));
</script></body></html>
"""


def write_report(out_dir: str, compare: str | None = None, path: str | None = None) -> Path:
    dest = Path(path) if path else Path(out_dir) / "report.html"
    dest.write_text(render(out_dir, compare), encoding="utf-8")
    return dest
