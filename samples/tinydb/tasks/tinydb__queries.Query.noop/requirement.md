# Implement `Query.noop`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.noop` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def noop(self) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Always evaluate to ``True``.
>
> Useful for having a base value when composing queries dynamically.

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `tests/test_queries.py::test_noop` (noop)

All other 203 tests in the suite must keep passing. Only change `tinydb/queries.py`.
