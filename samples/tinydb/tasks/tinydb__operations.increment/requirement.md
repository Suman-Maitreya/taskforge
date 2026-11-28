# Implement `increment`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/operations.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `increment` in `tinydb/operations.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def increment(field):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Increment a given field in the document by 1.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_operations.py::test_increment[json]` (increment)
- `tests/test_operations.py::test_increment[memory]` (increment)

All other 202 tests in the suite must keep passing. Only change `tinydb/operations.py`.
