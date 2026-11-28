# Fix a bug in `Table.upsert`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `Table.upsert` in `tinydb/table.py` no longer behaves as documented. 4 test(s) that exercise it now fail. The regression is a small change somewhere inside `Table.upsert`; the rest of the codebase is correct.

## Failing tests

- `tests/test_tinydb.py::test_upsert[json]` (upsert)
- `tests/test_tinydb.py::test_upsert[memory]` (upsert)
- `tests/test_tinydb.py::test_upsert_by_id[json]` (upsert by id)
- `tests/test_tinydb.py::test_upsert_by_id[memory]` (upsert by id)

## Acceptance criteria

- All the failing tests above pass.
- All other 200 tests in the suite keep passing.
- Only `tinydb/table.py` is changed; the tests are not edited.
