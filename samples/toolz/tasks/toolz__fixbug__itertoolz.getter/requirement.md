# Fix a bug in `getter`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the function `getter` in `toolz/itertoolz.py` no longer behaves as documented. 3 test(s) that exercise it now fail. The regression is a small change somewhere inside `getter`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_itertoolz.py::test_getter` (getter)
- `toolz/tests/test_itertoolz.py::test_groupby_non_callable` (groupby non callable)
- `toolz/tests/test_itertoolz.py::test_pluck` (pluck)

## Acceptance criteria

- All the failing tests above pass.
- All other 184 tests in the suite keep passing.
- Only `toolz/itertoolz.py` is changed; the tests are not edited.
