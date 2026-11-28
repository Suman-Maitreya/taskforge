# Implement `Query.map`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.map` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def map(self, fn: Callable[[Any], Any]) -> 'Query':
```

## Expected behaviour

The docstring in the stub describes the contract:

> Add a function to the query path. Similar to __getattr__ but for
> arbitrary functions.

## Acceptance criteria

These 4 test(s) currently fail and must pass:

- `tests/test_queries.py::test_callable_in_path_with_chain` (callable in path with chain)
- `tests/test_queries.py::test_callable_in_path_with_map` (callable in path with map)
- `tests/test_tables.py::test_query_cache_with_mutable_callable[json]` (query cache with mutable callable)
- `tests/test_tables.py::test_query_cache_with_mutable_callable[memory]` (query cache with mutable callable)

All other 200 tests in the suite must keep passing. Only change `tinydb/queries.py`.
