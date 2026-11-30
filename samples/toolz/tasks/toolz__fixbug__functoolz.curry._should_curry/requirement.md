# Fix a bug in `curry._should_curry`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the method `curry._should_curry` in `toolz/functoolz.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `curry._should_curry`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_functoolz.py::test_curry_passes_errors` (curry passes errors)
- `toolz/tests/test_functoolz.py::test_curry_unknown_args` (curry unknown args)

## Acceptance criteria

- All the failing tests above pass.
- All other 185 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
