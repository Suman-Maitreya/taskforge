# Sample tasks: new features for pallets/click

Five Harbor 0.25 task packages made by TaskForge from **click 8.5.1** at commit
`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1` (an unmodified release tag).
Each task asks an agent to add a feature that click does not have at that commit.

| Task | Area | What the agent must build | Fail-to-pass tests | Mutants caught | Harbor nop | Harbor oracle |
|---|---|---|---|---|---|---|
| `click__usage-error-epilog` | errors | `epilog` on `UsageError`/`BadParameter`, printed after the error | 4 | 4/4 by hand* | 0.0 | 1.0 |
| `click__completion-item-sort-priority` | completion | `priority` on `CompletionItem`, candidates sorted by it | 3 | 3/3 | 0.0 | 1.0 |
| `click__completion-item-metadata-filtering` | completion | a filter hook on `ShellComplete` for item metadata | 4 | 4/4 | 0.0 | 1.0 |
| `click__dl-col-spacing-config` | help | configurable gap between the two help columns | 4 | 4/5 | 0.0 | 1.0 |
| `click__clirunner-env-file-support` | testing | `env_file=` on `CliRunner.invoke` | 4 | 4/5 | 0.0 | 1.0 |

\* The automatic mutator found no site to change in this small patch, so four mutants were applied
by hand; the task's tests catch all four. Details are in that task's `validation.json`.

The five tasks touch four different parts of click. The highest word-overlap similarity between
any two of them is 0.18 (the factory rejects pairs above 0.35).

## What is in each task folder

```
instruction.md          the only file the agent sees
task.toml               repository, base_commit, licence, difficulty, counts
environment/Dockerfile  click cloned and checked out at base_commit, installed with pytest
solution/solve.sh       applies solution/solution.patch (the reference implementation)
tests/                  test.sh + grade.py, the new tests (test_feature.py),
                        fail_to_pass.json, pass_to_pass.json (2,410 existing tests + the new
                        tests that already pass), and a small pytest reporting plugin
validation.json         local checks, mutation results and the Harbor rewards
```

The grader gives reward 1.0 only if every fail-to-pass test passes **and** every pass-to-pass test
still passes; any regression gives 0.0.

## How they were made and checked

1. **Generation** (`python -m taskforge features --no-harbor -n 6`, run on Windows with a Gemini
   key): Gemini proposes features per area, TaskForge rejects ones that already exist upstream
   (AST check of names at HEAD and origin/HEAD) or are too similar to accepted ones, Gemini writes
   the change and the tests, and TaskForge checks locally that the new tests fail before the change,
   pass 3 of 3 times after it, the whole existing suite still passes, and the tests catch at least
   60% of mutants of the change. Log: `run-laptop-4.log` (4 kept, 11 dropped with reasons).
2. **Harbor validation** (`python -m taskforge harbor-check`, on Linux with Docker): pass-to-pass is
   narrowed to tests that pass 3 of 3 times inside the task image (24 pager tests need `less`, which
   the image lacks), then Harbor runs the `nop` agent (must score 0.0) and the `oracle` agent (must
   score 1.0). Log: `harbor-check-laptop-4.log`; raw verifier output in `harbor_evidence/`.
3. The fifth task, `completion-item-metadata-filtering`, was proposed in the same Gemini run but
   dropped on Windows. Replaying the recorded Gemini answers on Linux (`run-container-replay.log`),
   it passed every local check and Harbor.

To re-check any task yourself:

```
harbor run -p samples/click-features/tasks/click__dl-col-spacing-config -a nop    -k 1 -o /tmp/h -y   # reward 0.0
harbor run -p samples/click-features/tasks/click__dl-col-spacing-config -a oracle -k 1 -o /tmp/h -y   # reward 1.0
```
