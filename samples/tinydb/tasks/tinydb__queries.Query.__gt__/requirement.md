# Implement `Query.__gt__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.__gt__` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __gt__(self, rhs: Any) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Test a dict value for being greater than another value.
>
> >>> Query().f1 > 42
>
> :param rhs: The value to compare against

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_queries.py::test_gt` (gt)
- `tests/test_tinydb.py::test_query_cache` (query cache)

All other 202 tests in the suite must keep passing. Only change `tinydb/queries.py`.
