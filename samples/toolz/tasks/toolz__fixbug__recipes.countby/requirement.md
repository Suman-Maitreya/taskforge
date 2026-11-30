# Fix a bug in `countby`

**Codebase:** toolz 1.2.0 · **File:** `toolz/recipes.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `countby` in `toolz/recipes.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `countby`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_recipes.py::test_countby` (countby)

## Acceptance criteria

- All the failing tests above pass.
- All other 186 tests in the suite keep passing.
- Only `toolz/recipes.py` is changed; the tests are not edited.
