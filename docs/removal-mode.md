# Earlier mode: tasks by removing code (practice targets)

> This was TaskForge's first mode, built before the official Track 1 rules were published. The rules ask for **new-feature** tasks on pallets/click, zod or jsoncpp, so the submission uses the feature factory described in the main README. This mode still works and its tests still run; it is kept for reference.


A coding task factory for the Innodata AI Hackathon, Track 1 (Coding Task Factory).

TaskForge takes a well-tested codebase and makes three kinds of coding task from it:

- **Implement a feature:** a working function is cut out and must be written again.
- **Fix a bug:** a small, realistic bug (like `<` written as `<=`) is injected into a working
  function and must be found and fixed.
- **Write tests:** the tests for a function are deleted and must be written again. They are
  graded by mutation testing: they must pass on the real code and catch hidden bugs.

In both, the original code is the reference solution, and the project's own tests that break
become the task's tests. Every task is validated by actually running those tests before it
is kept.

## How it works

1. **Map tests to code.** Run the target's suite once under `coverage` with per-test contexts,
   so every source line knows which tests execute it.
2. **Mine candidates.** Walk the syntax tree for functions and methods with a real body and at
   least one test that executes it. Every skipped function is recorded with a reason.
3. **Measure a baseline.** Run the full suite 3 times. Only tests that pass all 3 times are used.
4. **Remove.** Replace the body with `raise NotImplementedError`, keeping the signature (and,
   by default, the docstring). This is the task's starting state, stored as `starter.patch`.
   For a fix-bug task, one token in the body is changed instead: a comparison, `and`/`or`,
   `+`/`-`, `True`/`False`, `is`/`is not`, `in`/`not in`, a dropped `not`, or a constant
   off by one. The mutant is picked by the seed, and up to 2 are tried per function.
5. **Validate.** A task is kept only if:
   - the starting state fails the same tests on 2 of 2 runs (these become `FAIL_TO_PASS`),
   - no test outside the feature's linked tests breaks (otherwise it is "core code"),
   - `reference.patch` restores the original file exactly, and
   - the restored code passes all `FAIL_TO_PASS` and `PASS_TO_PASS` tests 3 of 3 times.
   For a write-tests task, the tests that fail without the feature are deleted from the
   test files (at most 15, in at most 2 files). Up to 4 hidden mutants of the feature that
   those tests caught are stored for grading. The task is kept only if the rest of the
   suite still passes, does *not* already catch every mutant, and the deleted tests put back
   pass 3 of 3 times and catch all of them.
6. **Write the requirement.** A fix-bug task gets a bug report: the function, the failing
   tests and the acceptance criteria, never the faulty line. For implement-feature tasks,
   the requirement comes by default from a template (signature, docstring, tests). With
   `--requirements gemini`, Gemini writes a ticket from the signature, docstring, removed code
   and the failing tests. A leak check rejects any ticket that has a code block, copies a line
   of the removed code, or shares over 15% of its 6-token sequences; rejected tickets fall
   back to the template. Responses are cached in `cache/gemini/` by prompt hash, so reruns
   are byte-identical and cost nothing.
7. **Package.** Each task folder holds `task.json`, `requirement.md`, `starter.patch` and
   `reference.patch` (write-tests tasks also hold their hidden `mutants/`). The run writes
   `summary.json`, a SHA-256 `manifest.json` and `report.html`.
8. **Report.** `report.html` is one self-contained page of evidence: how each task was
   validated, what was rejected and why, task variety (files, difficulty, bug kinds) and the
   manifest digest. With `--compare` it also checks a second run is byte-identical.

## Setup

Python 3.10 or newer (developed on 3.13).

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

### Or with Docker

```bash
docker build -t taskforge .          # also runs TaskForge's own tests
docker run --rm -v "$PWD/out:/app/out" taskforge build --target targets/shopapp
docker run --rm -v "$PWD/out:/app/out" taskforge build --target targets/tinydb
```

On Windows PowerShell use `-v "${PWD}/out:/app/out"`. Output lands in `out/` on your machine.
Checked on 30 Nov 2026: the shop app build inside the container gave the same digest
(`a8a8cae254412ec1...`) as the checked-in sample.

### Gemini key (optional)

Copy `.env.example` to `.env` and put your key after `GEMINI_API_KEY=`. `.env` is ignored by
git; never put the key in `.env.example`. A free key comes from
https://aistudio.google.com/apikey. TaskForge picks the newest Gemini Flash model your key can
use if its default is retired; `python -m taskforge models` lists them, and `GEMINI_MODEL` in
`.env` picks one yourself.

Without a key, everything works and requirements come from the built-in template.

## Usage

```bash
# Generate and validate tasks from the bundled TinyDB 4.8.2 target (about 10 minutes)
python -m taskforge build --target targets/tinydb --seed 7

# Requirements written by Gemini instead of the template (needs a key, see below)
python -m taskforge build --requirements gemini --out out/tinydb-gemini

# The second target: a shop app with discount codes, tax and shipping (about 5 minutes)
python -m taskforge build --target targets/shopapp

# The third target: toolz 1.2.0, a real functional-programming library (about 10 minutes)
python -m taskforge build --target targets/toolz

# Only some task types (implement, bugfix, tests)
python -m taskforge build --types implement
python -m taskforge build --types bugfix,tests

# Harder variant: docstrings removed too
python -m taskforge build --out out/tinydb-nodoc --hide-docstrings

# Grade a solution patch against a task (defaults to the reference solution)
python -m taskforge verify out/tinydb/tasks/tinydb__table.Table.remove
python -m taskforge verify out/tinydb/tasks/tinydb__table.Table.remove --solution my_fix.patch

# Grade tests someone wrote for a write-tests task: reports how many hidden bugs they catch
python -m taskforge verify out/shopapp/tasks/shopapp__tests__money.split_evenly --target targets/shopapp --solution my_tests.patch

# Evidence report for an output folder, optionally checking a rerun is identical
python -m taskforge report out/tinydb --compare out/tinydb-rerun

# Run TaskForge's own unit tests
python -m pytest
```

## Current results (TinyDB 4.8.2, seed 7)

- 204 stable tests in the target suite, 0 flaky, 0 failing in the environment.
- 50 candidate features found, 64 functions skipped (too small, untested or abstract).
- **91 tasks accepted** in about 10 minutes:
  - **42 implement-feature** tasks; 8 dropped as core code (removing them breaks unrelated
    tests). 21 easy, 19 medium, 2 hard; 1 to 92 failing tests per task.
  - **39 fix-bug** tasks; 9 functions have no token worth mutating and 2 bugs broke
    unrelated tests. Bugs: 9 comparison, 8 `is`/`is not`, 5 `True`/`False`,
    5 `in`/`not in`, 4 `and`/`or`, 3 off-by-one, 3 dropped `not`, 2 arithmetic.
    25 easy, 10 medium, 4 hard.
  - **10 write-tests** tasks, each with 2 to 4 hidden mutants that the rest of the suite
    misses. 24 functions had fewer than 2 catchable mutants and 8 had tests too many or
    too spread out to remove cleanly.
- **Repeatable:** a fresh clone in a new virtual environment and a Docker container both
  reproduced the checked-in shop app sample digest exactly (30 Nov 2026). Earlier, runs on two different machines (Linux cloud on Python 3.13, and a Windows
  laptop) produced byte-identical output, checked on 28 Nov 2026 for implement-feature tasks.
  The current sample digest (all three types, template requirements) is `44e9679310d5fe0d...`.

### Second target: shop app (seed 7)

`targets/shopapp` is a small online-shop library (catalog, inventory, cart, discount codes,
tax, shipping, checkout; 123 tests) that echoes the hackathon's "add discount codes to a
shopping app" example. It was written for this project, unlike TinyDB, to show the factory
working on a different domain with **no changes to TaskForge's code**.

- 29 candidate features, 22 functions skipped.
- **70 tasks accepted** in about 5 minutes: 27 implement-feature, 24 fix-bug and 19
  write-tests (none of whose hidden mutants the remaining suite catches). Examples:
  implement `CodeBook.validate` (is a discount code usable on this cart today?),
  `best_combination` (stack codes or pick the best single one), `bogo_discount`; fix an
  inverted category check in `bogo_discount`.
- 1 injected bug survived every test (`best_combination`, 2 mutants tried): a real gap in
  the shop app's tests that the factory found and reported instead of shipping a task.
- Two runs gave the same digest `a8a8cae254412ec1...`.

### Third target: toolz 1.2.0 (seed 7)

`targets/toolz` is [toolz](https://github.com/pytoolz/toolz), a widely used library of
functional helpers (`groupby`, `merge_sorted`, `curry`, `compose`, `get_in` and so on),
vendored unchanged from its PyPI sdist (SHA-256 in `TARGET.json`) with its own 187-test
suite. Again, **no changes to the factory** beyond the target's `TARGET.json`.

- 79 candidate features, 43 functions skipped.
- **138 tasks accepted** in about 10 minutes: 62 implement-feature, 49 fix-bug and 27
  write-tests. 43 easy, 41 medium, 27 hard. Bugs: 10 off-by-one, 9 `is`/`is not`,
  8 comparison, 6 constant, 5 `and`/`or`, 5 dropped `not`, 3 arithmetic, 3 `in`/`not in`.
- One injected bug in `partition_all` made the tests loop forever. The runner stops a run
  after a time limit (`TASKFORGE_TEST_TIMEOUT`, default 120 seconds) and rejects the
  candidate as "tests hang", so a task never ships with a bug that would hang a grader.
- 3 injected bugs survived toolz's own suite (`curry.__init__`, `_restore_curry`,
  `dissoc`): real gaps in the upstream tests, reported instead of shipped.
- One test is skipped on Python before 3.14; it is excluded from the baseline.
- Two runs gave the same digest `97f99e01025ccc67...`.

Sample output for all three targets is in [`samples/`](../samples). Open
[`samples/tinydb/report.html`](../samples/tinydb/report.html),
[`samples/shopapp/report.html`](../samples/shopapp/report.html) or
[`samples/toolz/report.html`](../samples/toolz/report.html) in a browser for the evidence
report; each confirms a second, separate run was byte-identical.

## Adding your own codebase

Any Python project with a pytest suite works. Put it in `targets/<name>/` with a
`TARGET.json` next to its package:

```json
{"name": "mylib", "version": "1.2.0", "package": "mylib", "tests": "tests",
 "exclude": ["mylib/_version.py", "mylib/vendored/*"]}
```

Then run `python -m taskforge build --target targets/<name>`. The suite must pass cleanly
first; TaskForge checks this and stops if it does not. `exclude` takes exact paths or glob
patterns for files that should not become tasks.

## Layout

```
taskforge/        the factory (target, testmap, candidates, remove, mutate, writetests, patching, validate,
                  requirement, package, manifest, pipeline, verify, cli)
targets/tinydb/   pinned copy of TinyDB 4.8.2 (MIT) with its tests and TARGET.json
targets/shopapp/  the shop app target with its tests and TARGET.json
targets/toolz/    pinned copy of toolz 1.2.0 (BSD-3-Clause) with its tests and TARGET.json
samples/          example output, checked in
tests/            TaskForge's own unit tests
```

## Roadmap

- Multi-function features.

## Credits

TinyDB is by Markus Siemens and contributors, MIT licence (see `targets/tinydb/LICENSE`).
toolz is copyright Matthew Rocklin and contributors, BSD-3-Clause
licence (see `targets/toolz/LICENSE.txt`).
