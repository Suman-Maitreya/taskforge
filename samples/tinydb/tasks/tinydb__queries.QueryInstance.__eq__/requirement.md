# Implement `QueryInstance.__eq__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `QueryInstance.__eq__` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __eq__(self, other: object):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 9 test(s) currently fail and must pass:

- `tests/test_queries.py::test_equality` (equality)
- `tests/test_queries.py::test_hash` (hash)
- `tests/test_queries.py::test_path_exists` (path exists)
- `tests/test_tinydb.py::test_search[json]` (search)
- `tests/test_tinydb.py::test_search[memory]` (search)
- `tests/test_tinydb.py::test_search_no_results_cache[json]` (search no results cache)
- `tests/test_tinydb.py::test_search_no_results_cache[memory]` (search no results cache)
- `tests/test_tinydb.py::test_search_path[json]` (search path)
- `tests/test_tinydb.py::test_search_path[memory]` (search path)

All other 195 tests in the suite must keep passing. Only change `tinydb/queries.py`.
