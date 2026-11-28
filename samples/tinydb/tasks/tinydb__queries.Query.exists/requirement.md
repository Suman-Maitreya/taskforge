# Implement `Query.exists`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.exists` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def exists(self) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Test for a dict where a provided key exists.
>
> >>> Query().f1.exists()

## Acceptance criteria

These 11 test(s) currently fail and must pass:

- `tests/test_queries.py::test_has` (has)
- `tests/test_queries.py::test_has_key` (has key)
- `tests/test_queries.py::test_hash` (hash)
- `tests/test_queries.py::test_path_and` (path and)
- `tests/test_queries.py::test_path_exists` (path exists)
- `tests/test_tinydb.py::test_insert_multiple[json]` (insert multiple)
- `tests/test_tinydb.py::test_insert_multiple[memory]` (insert multiple)
- `tests/test_tinydb.py::test_search_no_results_cache[json]` (search no results cache)
- `tests/test_tinydb.py::test_search_no_results_cache[memory]` (search no results cache)
- `tests/test_tinydb.py::test_search_path[json]` (search path)
- `tests/test_tinydb.py::test_search_path[memory]` (search path)

All other 193 tests in the suite must keep passing. Only change `tinydb/queries.py`.
