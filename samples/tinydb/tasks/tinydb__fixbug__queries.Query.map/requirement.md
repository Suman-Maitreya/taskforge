# Fix a bug in `Query.map`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Query.map` in `tinydb/queries.py` no longer behaves as documented. 4 test(s) that exercise it now fail. The regression is a small change somewhere inside `Query.map`; the rest of the codebase is correct.

## Failing tests

- `tests/test_queries.py::test_callable_in_path_with_chain` (callable in path with chain)
- `tests/test_queries.py::test_callable_in_path_with_map` (callable in path with map)
- `tests/test_tables.py::test_query_cache_with_mutable_callable[json]` (query cache with mutable callable)
- `tests/test_tables.py::test_query_cache_with_mutable_callable[memory]` (query cache with mutable callable)

## Acceptance criteria

- All the failing tests above pass.
- All other 200 tests in the suite keep passing.
- Only `tinydb/queries.py` is changed; the tests are not edited.
