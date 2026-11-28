# Fix a bug in `QueryInstance.__and__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `QueryInstance.__and__` in `tinydb/queries.py` no longer behaves as documented. 3 test(s) that exercise it now fail. The regression is a small change somewhere inside `QueryInstance.__and__`; the rest of the codebase is correct.

## Failing tests

- `tests/test_queries.py::test_and` (and)
- `tests/test_queries.py::test_not` (not)
- `tests/test_queries.py::test_path_and` (path and)

## Acceptance criteria

- All the failing tests above pass.
- All other 201 tests in the suite keep passing.
- Only `tinydb/queries.py` is changed; the tests are not edited.
