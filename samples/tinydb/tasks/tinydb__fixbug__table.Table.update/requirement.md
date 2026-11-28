# Fix a bug in `Table.update`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the method `Table.update` in `tinydb/table.py` no longer behaves as documented. 9 test(s) that exercise it now fail. The regression is a small change somewhere inside `Table.update`; the rest of the codebase is correct.

## Failing tests

- `tests/test_storages.py::test_yaml` (yaml)
- `tests/test_tinydb.py::test_update[json]` (update)
- `tests/test_tinydb.py::test_update[memory]` (update)
- `tests/test_tinydb.py::test_update_all[json]` (update all)
- `tests/test_tinydb.py::test_update_all[memory]` (update all)
- `tests/test_tinydb.py::test_update_transform[json]` (update transform)
- `tests/test_tinydb.py::test_update_transform[memory]` (update transform)
- `tests/test_tinydb.py::test_upsert[json]` (upsert)
- `tests/test_tinydb.py::test_upsert[memory]` (upsert)

## Acceptance criteria

- All the failing tests above pass.
- All other 195 tests in the suite keep passing.
- Only `tinydb/table.py` is changed; the tests are not edited.
