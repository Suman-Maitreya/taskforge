# Fix a bug in `Table.get`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the method `Table.get` in `tinydb/table.py` no longer behaves as documented. 34 test(s) that exercise it now fail. The regression is a small change somewhere inside `Table.get`; the rest of the codebase is correct.

## Failing tests

- `tests/test_operations.py::test_add_int[json]` (add int)
- `tests/test_operations.py::test_add_int[memory]` (add int)
- `tests/test_operations.py::test_add_str[json]` (add str)
- `tests/test_operations.py::test_add_str[memory]` (add str)
- `tests/test_operations.py::test_decrement[json]` (decrement)
- `tests/test_operations.py::test_decrement[memory]` (decrement)
- `tests/test_operations.py::test_delete[json]` (delete)
- `tests/test_operations.py::test_delete[memory]` (delete)
- `tests/test_operations.py::test_increment[json]` (increment)
- `tests/test_operations.py::test_increment[memory]` (increment)
- `tests/test_operations.py::test_set[json]` (set)
- `tests/test_operations.py::test_set[memory]` (set)
- `tests/test_operations.py::test_subtract[json]` (subtract)
- `tests/test_operations.py::test_subtract[memory]` (subtract)
- `tests/test_storages.py::test_json_read` (json read)
- `tests/test_storages.py::test_json_readwrite` (json readwrite)
- `tests/test_storages.py::test_yaml` (yaml)
- `tests/test_tables.py::test_one_table[json]` (one table)
- `tests/test_tables.py::test_one_table[memory]` (one table)
- `tests/test_tinydb.py::test_contains[json]` (contains)
- `tests/test_tinydb.py::test_contains[memory]` (contains)
- `tests/test_tinydb.py::test_custom_mapping_type_with_json` (custom mapping type with json)
- `tests/test_tinydb.py::test_get[json]` (get)
- `tests/test_tinydb.py::test_get[memory]` (get)
- `tests/test_tinydb.py::test_get_idempotent[json]` (get idempotent)
- `tests/test_tinydb.py::test_get_idempotent[memory]` (get idempotent)
- `tests/test_tinydb.py::test_get_invalid[json]` (get invalid)
- `tests/test_tinydb.py::test_get_invalid[memory]` (get invalid)
- `tests/test_tinydb.py::test_get_multiple_ids[json]` (get multiple ids)
- `tests/test_tinydb.py::test_get_multiple_ids[memory]` (get multiple ids)
- `tests/test_tinydb.py::test_insert_multiple[json]` (insert multiple)
- `tests/test_tinydb.py::test_insert_multiple[memory]` (insert multiple)
- `tests/test_tinydb.py::test_upsert_by_id[json]` (upsert by id)
- `tests/test_tinydb.py::test_upsert_by_id[memory]` (upsert by id)

## Acceptance criteria

- All the failing tests above pass.
- All other 170 tests in the suite keep passing.
- Only `tinydb/table.py` is changed; the tests are not edited.
