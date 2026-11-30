# Fix a bug in `raises`

**Codebase:** toolz 1.2.0 · **File:** `toolz/utils.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `raises` in `toolz/utils.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `raises`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_utils.py::test_raises` (raises)

## Acceptance criteria

- All the failing tests above pass.
- All other 186 tests in the suite keep passing.
- Only `toolz/utils.py` is changed; the tests are not edited.
