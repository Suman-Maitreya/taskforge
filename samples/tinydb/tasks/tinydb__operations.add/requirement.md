# Implement `add`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/operations.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `add` in `tinydb/operations.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def add(field, n):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Add ``n`` to a given field in the document.

## Acceptance criteria

These 4 test(s) currently fail and must pass:

- `tests/test_operations.py::test_add_int[json]` (add int)
- `tests/test_operations.py::test_add_int[memory]` (add int)
- `tests/test_operations.py::test_add_str[json]` (add str)
- `tests/test_operations.py::test_add_str[memory]` (add str)

All other 200 tests in the suite must keep passing. Only change `tinydb/operations.py`.
