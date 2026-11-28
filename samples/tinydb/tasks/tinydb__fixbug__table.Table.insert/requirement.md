# Fix a bug in `Table.insert`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `Table.insert` in `tinydb/table.py` no longer behaves as documented. 49 test(s) that exercise it now fail. The regression is a small change somewhere inside `Table.insert`; the rest of the codebase is correct.

## Failing tests

- `tests/test_middlewares.py::test_caching_json_write` (caching json write)
- `tests/test_storages.py::test_in_memory_close` (in memory close)
- `tests/test_storages.py::test_json_kwargs` (json kwargs)
- `tests/test_storages.py::test_json_read` (json read)
- `tests/test_storages.py::test_json_readwrite` (json readwrite)
- `tests/test_storages.py::test_read_once` (read once)
- `tests/test_storages.py::test_yaml` (yaml)
- `tests/test_tables.py::test_multiple_tables[json]` (multiple tables)
- `tests/test_tables.py::test_multiple_tables[memory]` (multiple tables)
- `tests/test_tables.py::test_query_cache_size[json]` (query cache size)
- `tests/test_tables.py::test_query_cache_size[memory]` (query cache size)
- `tests/test_tables.py::test_query_cache_with_mutable_callable[json]` (query cache with mutable callable)
- `tests/test_tables.py::test_query_cache_with_mutable_callable[memory]` (query cache with mutable callable)
- `tests/test_tables.py::test_tables_list[json]` (tables list)
- `tests/test_tables.py::test_tables_list[memory]` (tables list)
- `tests/test_tables.py::test_zero_cache_size[json]` (zero cache size)
- `tests/test_tables.py::test_zero_cache_size[memory]` (zero cache size)
- `tests/test_tinydb.py::test_all[json]` (all)
- `tests/test_tinydb.py::test_all[memory]` (all)
- `tests/test_tinydb.py::test_custom_mapping_type_with_json` (custom mapping type with json)
- `tests/test_tinydb.py::test_delete` (delete)
- `tests/test_tinydb.py::test_doc_ids_json` (doc ids json)
- `tests/test_tinydb.py::test_drop_table` (drop table)
- `tests/test_tinydb.py::test_drop_tables[json]` (drop tables)
- `tests/test_tinydb.py::test_drop_tables[memory]` (drop tables)
- `tests/test_tinydb.py::test_gc` (gc)
- `tests/test_tinydb.py::test_insert[json]` (insert)
- `tests/test_tinydb.py::test_insert[memory]` (insert)
- `tests/test_tinydb.py::test_insert_ids[json]` (insert ids)
- `tests/test_tinydb.py::test_insert_ids[memory]` (insert ids)
- `tests/test_tinydb.py::test_insert_invalid_dict` (insert invalid dict)
- `tests/test_tinydb.py::test_insert_on_existing_db` (insert on existing db)
- `tests/test_tinydb.py::test_insert_string` (insert string)
- `tests/test_tinydb.py::test_insert_valid_mapping_type[json]` (insert valid mapping type)
- `tests/test_tinydb.py::test_insert_valid_mapping_type[memory]` (insert valid mapping type)
- `tests/test_tinydb.py::test_insert_with_doc_id[json]` (insert with doc id)
- `tests/test_tinydb.py::test_insert_with_doc_id[memory]` (insert with doc id)
- `tests/test_tinydb.py::test_insert_with_duplicate_doc_id[json]` (insert with duplicate doc id)
- `tests/test_tinydb.py::test_insert_with_duplicate_doc_id[memory]` (insert with duplicate doc id)
- `tests/test_tinydb.py::test_lambda_query` (lambda query)
- `tests/test_tinydb.py::test_multiple_dbs` (multiple dbs)
- `tests/test_tinydb.py::test_repr` (repr)
- `tests/test_tinydb.py::test_unique_ids` (unique ids)
- `tests/test_tinydb.py::test_update_returns_ids[json]` (update returns ids)
- `tests/test_tinydb.py::test_update_returns_ids[memory]` (update returns ids)
- `tests/test_tinydb.py::test_upsert[json]` (upsert)
- `tests/test_tinydb.py::test_upsert[memory]` (upsert)
- `tests/test_tinydb.py::test_upsert_by_id[json]` (upsert by id)
- `tests/test_tinydb.py::test_upsert_by_id[memory]` (upsert by id)

## Acceptance criteria

- All the failing tests above pass.
- All other 155 tests in the suite keep passing.
- Only `tinydb/table.py` is changed; the tests are not edited.
