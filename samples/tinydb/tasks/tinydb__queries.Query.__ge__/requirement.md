# Implement `Query.__ge__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.__ge__` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __ge__(self, rhs: Any) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Test a dict value for being greater than or equal to another value.
>
> >>> Query().f1 >= 42
>
> :param rhs: The value to compare against

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `tests/test_queries.py::test_ge` (ge)

All other 203 tests in the suite must keep passing. Only change `tinydb/queries.py`.
