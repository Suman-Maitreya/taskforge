# Implement `decrement`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/operations.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `decrement` in `tinydb/operations.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def decrement(field):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Decrement a given field in the document by 1.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_operations.py::test_decrement[json]` (decrement)
- `tests/test_operations.py::test_decrement[memory]` (decrement)

All other 202 tests in the suite must keep passing. Only change `tinydb/operations.py`.
