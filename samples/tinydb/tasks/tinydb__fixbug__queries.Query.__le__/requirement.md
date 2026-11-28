# Fix a bug in `Query.__le__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Query.__le__` in `tinydb/queries.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `Query.__le__`; the rest of the codebase is correct.

## Failing tests

- `tests/test_queries.py::test_le` (le)

## Acceptance criteria

- All the failing tests above pass.
- All other 203 tests in the suite keep passing.
- Only `tinydb/queries.py` is changed; the tests are not edited.
