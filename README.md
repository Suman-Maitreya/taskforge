# TaskForge

A coding task factory for the Innodata AI Hackathon, Track 1 (Coding Task Factory).

TaskForge takes a well-tested codebase and makes two kinds of coding task from it:

- **Implement a feature:** a working function is cut out and must be written again.
- **Fix a bug:** a small, realistic bug (like `<` written as `<=`) is injected into a working
  function and must be found and fixed.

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
6. **Write the requirement.** A fix-bug task gets a bug report: the function, the failing
   tests and the acceptance criteria, never the faulty line. For implement-feature tasks,
   the requirement comes by default from a template (signature, docstring, tests). With
   `--requirements gemini`, Gemini writes a ticket from the signature, docstring, removed code
   and the failing tests. A leak check rejects any ticket that has a code block, copies a line
   of the removed code, or shares over 15% of its 6-token sequences; rejected tickets fall
   back to the template. Responses are cached in `cache/gemini/` by prompt hash, so reruns
   are byte-identical and cost nothing.
7. **Package.** Each task folder holds `task.json`, `requirement.md`, `starter.patch` and
   `reference.patch`. The run writes `summary.json` and a SHA-256 `manifest.json`.

## Setup

Python 3.10 or newer (developed on 3.13).

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

### Gemini key (optional)

Copy `.env.example` to `.env` and put your key after `GEMINI_API_KEY=`. `.env` is ignored by
git; never put the key in `.env.example`. A free key comes from
https://aistudio.google.com/apikey. TaskForge picks the newest Gemini Flash model your key can
use if its default is retired; `python -m taskforge models` lists them, and `GEMINI_MODEL` in
`.env` picks one yourself.

Without a key, everything works and requirements come from the built-in template.

## Usage

```bash
# Generate and validate tasks from the bundled TinyDB 4.8.2 target (about 5 minutes)
python -m taskforge build --target targets/tinydb --seed 7

# Requirements written by Gemini instead of the template (needs a key, see below)
python -m taskforge build --requirements gemini --out out/tinydb-gemini

# The second target: a shop app with discount codes, tax and shipping (about 2 minutes)
python -m taskforge build --target targets/shopapp

# Only one task type
python -m taskforge build --types implement
python -m taskforge build --types bugfix

# Harder variant: docstrings removed too
python -m taskforge build --out out/tinydb-nodoc --hide-docstrings

# Grade a solution patch against a task (defaults to the reference solution)
python -m taskforge verify out/tinydb/tasks/tinydb__table.Table.remove
python -m taskforge verify out/tinydb/tasks/tinydb__table.Table.remove --solution my_fix.patch

# Run TaskForge's own unit tests
python -m pytest
```

## Current results (TinyDB 4.8.2, seed 7)

- 204 stable tests in the target suite, 0 flaky, 0 failing in the environment.
- 50 candidate features found, 64 functions skipped (too small, untested or abstract).
- **81 tasks accepted** in about 7 minutes:
  - **42 implement-feature** tasks; 8 dropped as core code (removing them breaks unrelated
    tests). 21 easy, 19 medium, 2 hard; 1 to 92 failing tests per task.
  - **39 fix-bug** tasks; 9 functions have no token worth mutating and 2 bugs broke
    unrelated tests. Bugs: 9 comparison, 8 `is`/`is not`, 5 `True`/`False`,
    5 `in`/`not in`, 4 `and`/`or`, 3 off-by-one, 3 dropped `not`, 2 arithmetic.
    25 easy, 10 medium, 4 hard.
- **Repeatable:** runs on two different machines (Linux cloud on Python 3.13, and a Windows
  laptop) produced byte-identical output, checked on 28 Nov 2026 for implement-feature tasks.
  The current sample digest (both types, template requirements) is `ad73a7f6fa8f5fdd...`.

### Second target: shop app (seed 7)

`targets/shopapp` is a small online-shop library (catalog, inventory, cart, discount codes,
tax, shipping, checkout; 123 tests) that echoes the hackathon's "add discount codes to a
shopping app" example. It was written for this project, unlike TinyDB, to show the factory
working on a different domain with **no changes to TaskForge's code**.

- 29 candidate features, 22 functions skipped.
- **51 tasks accepted** in about 2 minutes: 27 implement-feature, 24 fix-bug. Examples:
  implement `CodeBook.validate` (is a discount code usable on this cart today?),
  `best_combination` (stack codes or pick the best single one), `bogo_discount`; fix an
  inverted category check in `bogo_discount`.
- 1 injected bug survived every test (`best_combination`, 2 mutants tried): a real gap in
  the shop app's tests that the factory found and reported instead of shipping a task.
- Two runs gave the same digest `0442aafadb7a7102...`.

Sample output for both targets is in [`samples/`](samples).

## Adding your own codebase

Any Python project with a pytest suite works. Put it in `targets/<name>/` with a
`TARGET.json` next to its package:

```json
{"name": "mylib", "version": "1.2.0", "package": "mylib", "tests": "tests",
 "exclude": ["mylib/_version.py"]}
```

Then run `python -m taskforge build --target targets/<name>`. The suite must pass cleanly
first; TaskForge checks this and stops if it does not.

## Layout

```
taskforge/        the factory (target, testmap, candidates, remove, mutate, patching, validate,
                  requirement, package, manifest, pipeline, verify, cli)
targets/tinydb/   pinned copy of TinyDB 4.8.2 (MIT) with its tests and TARGET.json
targets/shopapp/  the shop app target with its tests and TARGET.json
samples/          example output, checked in
tests/            TaskForge's own unit tests
```

## Roadmap

- Write-missing-tests task type, graded by how many injected bugs the new tests catch.
- Multi-function features.
- HTML evidence report, Docker image.

## Credits

TinyDB is by Markus Siemens and contributors, MIT licence (see `targets/tinydb/LICENSE`).
