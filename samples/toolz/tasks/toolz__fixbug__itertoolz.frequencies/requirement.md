# Fix a bug in `frequencies`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `frequencies` in `toolz/itertoolz.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `frequencies`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_itertoolz.py::test_frequencies` (frequencies)
- `toolz/tests/test_recipes.py::test_countby` (countby)

## Acceptance criteria

- All the failing tests above pass.
- All other 185 tests in the suite keep passing.
- Only `toolz/itertoolz.py` is changed; the tests are not edited.
