# Fix a bug in `TinyDB.drop_table`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/database.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `TinyDB.drop_table` in `tinydb/database.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `TinyDB.drop_table`; the rest of the codebase is correct.

## Failing tests

- `tests/test_tinydb.py::test_drop_table` (drop table)

## Acceptance criteria

- All the failing tests above pass.
- All other 203 tests in the suite keep passing.
- Only `tinydb/database.py` is changed; the tests are not edited.
