# Fix a bug in `Query.exists`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Query.exists` in `tinydb/queries.py` no longer behaves as documented. 8 test(s) that exercise it now fail. The regression is a small change somewhere inside `Query.exists`; the rest of the codebase is correct.

## Failing tests

- `tests/test_queries.py::test_has` (has)
- `tests/test_queries.py::test_has_key` (has key)
- `tests/test_queries.py::test_path_and` (path and)
- `tests/test_queries.py::test_path_exists` (path exists)
- `tests/test_tinydb.py::test_insert_multiple[json]` (insert multiple)
- `tests/test_tinydb.py::test_insert_multiple[memory]` (insert multiple)
- `tests/test_tinydb.py::test_search_path[json]` (search path)
- `tests/test_tinydb.py::test_search_path[memory]` (search path)

## Acceptance criteria

- All the failing tests above pass.
- All other 196 tests in the suite keep passing.
- Only `tinydb/queries.py` is changed; the tests are not edited.
