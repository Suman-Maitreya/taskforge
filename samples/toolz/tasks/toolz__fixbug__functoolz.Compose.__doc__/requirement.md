# Fix a bug in `Compose.__doc__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `Compose.__doc__` in `toolz/functoolz.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `Compose.__doc__`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_functoolz.py::test_compose_metadata` (compose metadata)

## Acceptance criteria

- All the failing tests above pass.
- All other 186 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
