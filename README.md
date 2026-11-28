# TaskForge

A coding task factory for the Innodata AI Hackathon, Track 1 (Coding Task Factory).

TaskForge takes a real, well-tested codebase, cuts a working feature out of it, and turns
the gap into a coding task. The removed code is the reference solution. The project's own
tests that break without it become the task's tests. Every task is validated by actually
running those tests before it is kept.

## How it works

1. **Map tests to code.** Run the target's suite once under `coverage` with per-test contexts,
   so every source line knows which tests execute it.
2. **Mine candidates.** Walk the syntax tree for functions and methods with a real body and at
   least one test that executes it. Every skipped function is recorded with a reason.
3. **Measure a baseline.** Run the full suite 3 times. Only tests that pass all 3 times are used.
4. **Remove.** Replace the body with `raise NotImplementedError`, keeping the signature (and,
   by default, the docstring). This is the task's starting state, stored as `starter.patch`.
5. **Validate.** A task is kept only if:
   - removing the feature fails the same tests on 2 of 2 runs (these become `FAIL_TO_PASS`),
   - no test outside the feature's linked tests breaks (otherwise it is "core code"),
   - `reference.patch` restores the original file exactly, and
   - the restored code passes all `FAIL_TO_PASS` and `PASS_TO_PASS` tests 3 of 3 times.
6. **Write the requirement.** By default from a template (signature, docstring, tests). With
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
# Generate and validate tasks from the bundled TinyDB 4.8.2 target (about 3 minutes)
python -m taskforge build --target targets/tinydb --out out/tinydb --seed 7

# Requirements written by Gemini instead of the template (needs a key, see below)
python -m taskforge build --requirements gemini --out out/tinydb-gemini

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
- **42 tasks accepted**, 8 dropped as core code (removing them breaks unrelated tests).
- 21 easy, 19 medium, 2 hard, across 6 source files; 1 to 92 failing tests per task.
- **Repeatable:** runs on two different machines (Linux cloud on Python 3.13, and a Windows
  laptop) produced byte-identical output, checked on 28 Nov 2026. The current sample digest
  with template requirements is `f8efc0041a8b687b...`.

Sample output from that run is in [`samples/tinydb`](samples/tinydb).

## Layout

```
taskforge/        the factory (target, testmap, candidates, remove, patching, validate,
                  requirement, package, manifest, pipeline, verify, cli)
targets/tinydb/   pinned copy of TinyDB 4.8.2 (MIT) with its tests and TARGET.json
samples/          example output, checked in
tests/            TaskForge's own unit tests
```

## Roadmap

- More task types: fix an injected bug, write missing tests.
- Multi-function features and a second target (a small shop app with discount codes).
- HTML evidence report, Docker image.

## Credits

TinyDB is by Markus Siemens and contributors, MIT licence (see `targets/tinydb/LICENSE`).
