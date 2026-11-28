# Implement `TinyDB.__repr__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/database.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `TinyDB.__repr__` in `tinydb/database.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __repr__(self):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `tests/test_tinydb.py::test_repr` (repr)

All other 203 tests in the suite must keep passing. Only change `tinydb/database.py`.
