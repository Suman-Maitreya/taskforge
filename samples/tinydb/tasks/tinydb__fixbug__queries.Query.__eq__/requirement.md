# Fix a bug in `Query.__eq__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Query.__eq__` in `tinydb/queries.py` no longer behaves as documented. 67 test(s) that exercise it now fail. The regression is a small change somewhere inside `Query.__eq__`; the rest of the codebase is correct.

## Failing tests

- `tests/test_queries.py::test_all` (all)
- `tests/test_queries.py::test_and` (and)
- `tests/test_queries.py::test_callable_in_path_with_chain` (callable in path with chain)
- `tests/test_queries.py::test_callable_in_path_with_map` (callable in path with map)
- `tests/test_queries.py::test_eq` (eq)
- `tests/test_queries.py::test_get_item` (get item)
- `tests/test_queries.py::test_has` (has)
- `tests/test_queries.py::test_not` (not)
- `tests/test_queries.py::test_or` (or)
- `tests/test_queries.py::test_orm_usage` (orm usage)
- `tests/test_queries.py::test_path_and` (path and)
- `tests/test_storages.py::test_json_read` (json read)
- `tests/test_storages.py::test_json_readwrite` (json readwrite)
- `tests/test_storages.py::test_yaml` (yaml)
- `tests/test_tables.py::test_multiple_tables[json]` (multiple tables)
- `tests/test_tables.py::test_multiple_tables[memory]` (multiple tables)
- `tests/test_tables.py::test_one_table[json]` (one table)
- `tests/test_tables.py::test_one_table[memory]` (one table)
- `tests/test_tables.py::test_query_cache[json]` (query cache)
- `tests/test_tables.py::test_query_cache[memory]` (query cache)
- `tests/test_tables.py::test_query_cache_size[json]` (query cache size)
- `tests/test_tables.py::test_query_cache_size[memory]` (query cache size)
- `tests/test_tables.py::test_query_cache_with_mutable_callable[json]` (query cache with mutable callable)
- `tests/test_tables.py::test_query_cache_with_mutable_callable[memory]` (query cache with mutable callable)
- `tests/test_tables.py::test_zero_cache_size[json]` (zero cache size)
- `tests/test_tables.py::test_zero_cache_size[memory]` (zero cache size)
- `tests/test_tinydb.py::test_contains[json]` (contains)
- `tests/test_tinydb.py::test_contains[memory]` (contains)
- `tests/test_tinydb.py::test_count[json]` (count)
- `tests/test_tinydb.py::test_count[memory]` (count)
- `tests/test_tinydb.py::test_custom_mapping_type_with_json` (custom mapping type with json)
- `tests/test_tinydb.py::test_delete` (delete)
- `tests/test_tinydb.py::test_doc_ids_json` (doc ids json)
- `tests/test_tinydb.py::test_gc` (gc)
- `tests/test_tinydb.py::test_get[json]` (get)
- `tests/test_tinydb.py::test_get[memory]` (get)
- `tests/test_tinydb.py::test_insert[json]` (insert)
- `tests/test_tinydb.py::test_insert[memory]` (insert)
- `tests/test_tinydb.py::test_insert_multiple[json]` (insert multiple)
- `tests/test_tinydb.py::test_insert_multiple[memory]` (insert multiple)
- `tests/test_tinydb.py::test_insert_valid_mapping_type[json]` (insert valid mapping type)
- `tests/test_tinydb.py::test_insert_valid_mapping_type[memory]` (insert valid mapping type)
- `tests/test_tinydb.py::test_remove[json]` (remove)
- `tests/test_tinydb.py::test_remove[memory]` (remove)
- `tests/test_tinydb.py::test_remove_multiple[json]` (remove multiple)
- `tests/test_tinydb.py::test_remove_multiple[memory]` (remove multiple)
- `tests/test_tinydb.py::test_remove_returns_ids[json]` (remove returns ids)
- `tests/test_tinydb.py::test_remove_returns_ids[memory]` (remove returns ids)
- `tests/test_tinydb.py::test_search[json]` (search)
- `tests/test_tinydb.py::test_search[memory]` (search)
- `tests/test_tinydb.py::test_unique_ids` (unique ids)
- `tests/test_tinydb.py::test_update_all[json]` (update all)
- `tests/test_tinydb.py::test_update_all[memory]` (update all)
- `tests/test_tinydb.py::test_update_ids[json]` (update ids)
- `tests/test_tinydb.py::test_update_ids[memory]` (update ids)
- `tests/test_tinydb.py::test_update_multiple[json]` (update multiple)
- `tests/test_tinydb.py::test_update_multiple[memory]` (update multiple)
- `tests/test_tinydb.py::test_update_multiple_operation[json]` (update multiple operation)
- `tests/test_tinydb.py::test_update_multiple_operation[memory]` (update multiple operation)
- `tests/test_tinydb.py::test_update_returns_ids[json]` (update returns ids)
- `tests/test_tinydb.py::test_update_returns_ids[memory]` (update returns ids)
- `tests/test_tinydb.py::test_update_transform[json]` (update transform)
- `tests/test_tinydb.py::test_update_transform[memory]` (update transform)
- `tests/test_tinydb.py::test_upsert[json]` (upsert)
- `tests/test_tinydb.py::test_upsert[memory]` (upsert)
- `tests/test_tinydb.py::test_upsert_by_id[json]` (upsert by id)
- `tests/test_tinydb.py::test_upsert_by_id[memory]` (upsert by id)

## Acceptance criteria

- All the failing tests above pass.
- All other 137 tests in the suite keep passing.
- Only `tinydb/queries.py` is changed; the tests are not edited.
