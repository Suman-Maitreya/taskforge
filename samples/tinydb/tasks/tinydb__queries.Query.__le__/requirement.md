# Implement `Query.__le__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.__le__` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __le__(self, rhs: Any) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Test a dict value for being lower than or equal to another value.
>
> >>> where('f1') <= 42
>
> :param rhs: The value to compare against

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `tests/test_queries.py::test_le` (le)

All other 203 tests in the suite must keep passing. Only change `tinydb/queries.py`.
