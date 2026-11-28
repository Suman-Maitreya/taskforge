# Implement `Query.__ne__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.__ne__` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __ne__(self, rhs: Any):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Test a dict value for inequality.
>
> >>> Query().f1 != 42
>
> :param rhs: The value to compare against

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `tests/test_queries.py::test_ne` (ne)

All other 203 tests in the suite must keep passing. Only change `tinydb/queries.py`.
