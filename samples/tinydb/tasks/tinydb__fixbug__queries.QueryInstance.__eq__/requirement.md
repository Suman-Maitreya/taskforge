# Fix a bug in `QueryInstance.__eq__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `QueryInstance.__eq__` in `tinydb/queries.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `QueryInstance.__eq__`; the rest of the codebase is correct.

## Failing tests

- `tests/test_queries.py::test_hash` (hash)
- `tests/test_queries.py::test_path_exists` (path exists)

## Acceptance criteria

- All the failing tests above pass.
- All other 202 tests in the suite keep passing.
- Only `tinydb/queries.py` is changed; the tests are not edited.
