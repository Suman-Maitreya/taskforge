# Implement `Table.__repr__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Table.__repr__` in `tinydb/table.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __repr__(self):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_tables.py::test_table_repr[json]` (table repr)
- `tests/test_tables.py::test_table_repr[memory]` (table repr)

All other 202 tests in the suite must keep passing. Only change `tinydb/table.py`.
