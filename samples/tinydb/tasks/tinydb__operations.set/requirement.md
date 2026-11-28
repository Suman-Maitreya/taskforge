# Implement `set`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/operations.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `set` in `tinydb/operations.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def set(field, val):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Set a given field to ``val``.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_operations.py::test_set[json]` (set)
- `tests/test_operations.py::test_set[memory]` (set)

All other 202 tests in the suite must keep passing. Only change `tinydb/operations.py`.
