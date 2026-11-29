# Fix a bug in `Table.remove`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the method `Table.remove` in `tinydb/table.py` no longer behaves as documented. 13 test(s) that exercise it now fail. The regression is a small change somewhere inside `Table.remove`; the rest of the codebase is correct.

## Failing tests

- `tests/test_storages.py::test_json_readwrite` (json readwrite)
- `tests/test_tables.py::test_lru_cache[json]` (lru cache)
- `tests/test_tables.py::test_lru_cache[memory]` (lru cache)
- `tests/test_tinydb.py::test_delete` (delete)
- `tests/test_tinydb.py::test_remove[json]` (remove)
- `tests/test_tinydb.py::test_remove[memory]` (remove)
- `tests/test_tinydb.py::test_remove_all_fails[json]` (remove all fails)
- `tests/test_tinydb.py::test_remove_all_fails[memory]` (remove all fails)
- `tests/test_tinydb.py::test_remove_multiple[json]` (remove multiple)
- `tests/test_tinydb.py::test_remove_multiple[memory]` (remove multiple)
- `tests/test_tinydb.py::test_remove_returns_ids[json]` (remove returns ids)
- `tests/test_tinydb.py::test_remove_returns_ids[memory]` (remove returns ids)
- `tests/test_tinydb.py::test_unique_ids` (unique ids)

## Acceptance criteria

- All the failing tests above pass.
- All other 191 tests in the suite keep passing.
- Only `tinydb/table.py` is changed; the tests are not edited.
