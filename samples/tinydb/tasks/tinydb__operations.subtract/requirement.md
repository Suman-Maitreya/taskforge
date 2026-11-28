# Implement `subtract`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/operations.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `subtract` in `tinydb/operations.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def subtract(field, n):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Subtract ``n`` to a given field in the document.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_operations.py::test_subtract[json]` (subtract)
- `tests/test_operations.py::test_subtract[memory]` (subtract)

All other 202 tests in the suite must keep passing. Only change `tinydb/operations.py`.
