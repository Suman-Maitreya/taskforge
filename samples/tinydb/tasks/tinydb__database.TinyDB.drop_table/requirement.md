# Implement `TinyDB.drop_table`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/database.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `TinyDB.drop_table` in `tinydb/database.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def drop_table(self, name: str) -> None:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Drop a specific table from the database. **CANNOT BE REVERSED!**
>
> :param name: The name of the table to drop.

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `tests/test_tinydb.py::test_drop_table` (drop table)

All other 203 tests in the suite must keep passing. Only change `tinydb/database.py`.
