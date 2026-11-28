# Fix a bug in `decrement`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/operations.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `decrement` in `tinydb/operations.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `decrement`; the rest of the codebase is correct.

## Failing tests

- `tests/test_operations.py::test_decrement[json]` (decrement)
- `tests/test_operations.py::test_decrement[memory]` (decrement)

## Acceptance criteria

- All the failing tests above pass.
- All other 202 tests in the suite keep passing.
- Only `tinydb/operations.py` is changed; the tests are not edited.
