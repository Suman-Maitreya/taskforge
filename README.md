# TaskForge

A coding task factory for the Innodata AI Hackathon, Track 1 (Coding Task Factory).

TaskForge takes a real repository at a pinned release commit and produces **new-feature coding
tasks** for AI agents, packaged for Harbor 0.25.
Each task asks for behaviour the repository does not have yet, ships with a reference
implementation and new tests, and is kept only after it has been proven to work:

- the new tests **fail** on the untouched repository (Harbor's `nop` agent scores **0.0**),
- the reference solution makes them **pass**, 3 runs out of 3, with **no regression** in the
  existing suite (Harbor's `oracle` agent scores **1.0**),
- the tests are strong enough to catch **at least 60% of mutants** of the reference solution, and
- the feature really is new (checked against the code at the base commit and on upstream's
  default branch) and different from every other accepted task.

Target repository: **pallets/click 8.5.1**, commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`.
Five validated sample tasks are in [`samples/click-features/`](samples/click-features).

## How it works

```
 repos/click.json ──► checkout at base commit ──► baseline: full suite 3x (local) and 3x in the task image
                                                     │
   for each area of click (types, options, help, groups, testing, termui, errors, completion):
                                                     ▼
 1 PROPOSE    Gemini reads the area's source and proposes 3 new features (rules, exact names, new identifiers)
 2 NOVELTY    reject if any new identifier already exists (AST of the package at HEAD and origin/HEAD)
 3 VARIETY    reject if too similar to an accepted task (word overlap > 0.35)
 4 IMPLEMENT  Gemini writes find/replace edits to src/ and a new pytest module
 5 CHECK      locally, in a venv with click installed:
                • >= 3 new tests fail before the change            (fail_to_pass)
                • all of them pass 3/3 after it, existing suite still green
                • up to 10 mutants of the added code; >= 60% must be caught
 6 REPAIR     on failure, the exact problem goes back to Gemini (up to 2 rounds)
 7 INSTRUCT   Gemini writes instruction.md; a leak check rejects text that reveals the solution
 8 PACKAGE    Harbor task: instruction.md, task.toml, environment/Dockerfile, solution/, tests/
 9 HARBOR     harbor run -a nop  → must be 0.0;  harbor run -a oracle → must be 1.0
```

Everything a run decides is written down: `summary.json` lists every candidate with the stage
and reason it was dropped, and `manifest.json` holds a SHA-256 of every output file.

**Repeatable and cheap to rerun.** Every Gemini answer is cached by a hash of its prompt in
`cache/gemini/`. A rerun with the same seed replays those answers without a key or any API call.
If Gemini is overloaded, TaskForge waits and retries, then falls back to another Flash model.

**Generation and validation can run on different machines.** Generation needs a Gemini key;
Harbor needs Docker. `features --no-harbor` makes the tasks, and `harbor-check` validates them
later on any machine with Docker (this is how the samples were made: generated on a Windows
laptop, validated on Linux).

## What a task looks like

```
click__dl-col-spacing-config/
  instruction.md          the only file the agent sees: the feature request and its exact rules
  task.toml               repository, base_commit (full hash), licence, difficulty, counts
  environment/Dockerfile  click cloned at base_commit and installed with pytest
  solution/solve.sh       applies solution/solution.patch (the reference implementation)
  tests/test.sh           runs the suite in the container and grades it (grade.py)
  tests/test_feature.py   the new tests
  tests/fail_to_pass.json tests that must go from failing to passing
  tests/pass_to_pass.json existing tests (and new guard tests) that must keep passing
  validation.json         local checks, mutation results, Harbor rewards
```

Reward is 1.0 only if every fail-to-pass test passes and every pass-to-pass test still passes.

## Setup

Python 3.10 or newer, git, and for Harbor validation Docker and Harbor 0.25.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pip install "harbor==0.25.*"        # only where Harbor checks will run
```

**Gemini key.** Copy `.env.example` to `.env` and put your key after `GEMINI_API_KEY=`
(free keys: https://aistudio.google.com/apikey). `.env` is ignored by git. Without a key,
runs replay cached answers only.

## Usage

```bash
# Generate tasks and validate them with Harbor, all on one machine (needs key + Docker)
python -m taskforge features -n 5 --out out/click-features

# Generate only (needs the key, not Docker) ...
python -m taskforge features -n 6 --no-harbor --out out/click-features
# ... then validate those tasks with Harbor on a machine with Docker
python -m taskforge harbor-check out/click-features

# Check one sample task by hand
harbor run -p samples/click-features/tasks/click__dl-col-spacing-config -a nop    -k 1 -o /tmp/h -y
harbor run -p samples/click-features/tasks/click__dl-col-spacing-config -a oracle -k 1 -o /tmp/h -y

# TaskForge's own unit tests
python -m pytest
```

Useful options: `--seed` (default 7), `--max-candidates` (default 18), `--repairs` (default 2),
`--model` (a Gemini model id). For a slow free-tier key: `GEMINI_MIN_INTERVAL=10` spaces calls
out, `GEMINI_BUSY_WAITS=30,60,120` sets the back-off when the API is busy.

## Results

From one generation run (15 candidates) plus Harbor validation:

| Task | Area | Fail-to-pass | Mutants caught | nop | oracle |
|---|---|---|---|---|---|
| Add epilog support to `UsageError` | errors | 4 | 4/4 (by hand) | 0.0 | 1.0 |
| Priority-based sorting for completion items | completion | 3 | 3/3 | 0.0 | 1.0 |
| Metadata filtering in `ShellComplete` | completion | 4 | 4/4 | 0.0 | 1.0 |
| Configurable column spacing in help lists | help | 4 | 4/5 | 0.0 | 1.0 |
| `env_file` support for `CliRunner.invoke` | testing | 4 | 4/5 | 0.0 | 1.0 |

What the checks threw away, from the same run:

- 3 proposals were **not new** (`ShellComplete.source_vars`, `Command.format_help` and
  `ClickException.exit_code` already exist upstream).
- 2 reference changes **broke tests** on Windows and were dropped there (one of them passed on
  Linux and is task 3 above).
- 6 were lost to Gemini being overloaded (HTTP 503); they are cached for the next run.

The task image passes 2,410 of click's 2,459 tests 3 times out of 3. The rest are skipped or
need a pager (`less`) the image does not have, so they are left out of pass-to-pass instead of
making every task fail.

## Models and tools

- **Gemini** (Google, `gemini-3-flash-preview` with automatic fallback to other Gemini Flash
  models) proposes the features, writes the reference implementation and tests, repairs them
  and writes the instructions. All answers are cached in `cache/gemini/`.
- **Claude Code** (Anthropic) was used as a coding assistant to build TaskForge itself.
- **Harbor 0.25** and **Docker** run the nop and oracle validation. **pytest** runs every check.

## Layout

```
taskforge/factory/  the feature factory: repo (checkout, venv, novelty), generate (prompts),
                    edits, check (baseline, fail/pass, mutants), harbor (packaging, Docker,
                    Harbor runs), finish (harbor-check), pipeline
taskforge/llm.py    Gemini client: caching, retries, model fallback
repos/click.json    the target: repository, commit, test command, areas of the code
samples/            click-features (the submission) and older practice output
cache/gemini/       recorded Gemini answers
tests/              TaskForge's own unit tests
docs/               the earlier remove-and-restore mode on practice targets
```

## Credits

click is by the Pallets team and contributors, BSD-3-Clause licence. Task packages include a
patch against click under the same licence.
