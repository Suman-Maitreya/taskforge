# Implement `LRUCache.set`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/utils.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `LRUCache.set` in `tinydb/utils.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def set(self, key: K, value: V):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 53 test(s) currently fail and must pass:

- `tests/test_tables.py::test_lru_cache[json]` (lru cache)
- `tests/test_tables.py::test_lru_cache[memory]` (lru cache)
- `tests/test_tables.py::test_multiple_tables[json]` (multiple tables)
- `tests/test_tables.py::test_multiple_tables[memory]` (multiple tables)
- `tests/test_tables.py::test_query_cache[json]` (query cache)
- `tests/test_tables.py::test_query_cache[memory]` (query cache)
- `tests/test_tables.py::test_query_cache_size[json]` (query cache size)
- `tests/test_tables.py::test_query_cache_size[memory]` (query cache size)
- `tests/test_tables.py::test_zero_cache_size[json]` (zero cache size)
- `tests/test_tables.py::test_zero_cache_size[memory]` (zero cache size)
- `tests/test_tinydb.py::test_count[json]` (count)
- `tests/test_tinydb.py::test_count[memory]` (count)
- `tests/test_tinydb.py::test_custom_mapping_type_with_json` (custom mapping type with json)
- `tests/test_tinydb.py::test_delete` (delete)
- `tests/test_tinydb.py::test_doc_ids_json` (doc ids json)
- `tests/test_tinydb.py::test_gc` (gc)
- `tests/test_tinydb.py::test_insert[json]` (insert)
- `tests/test_tinydb.py::test_insert[memory]` (insert)
- `tests/test_tinydb.py::test_insert_multiple[json]` (insert multiple)
- `tests/test_tinydb.py::test_insert_multiple[memory]` (insert multiple)
- `tests/test_tinydb.py::test_insert_valid_mapping_type[json]` (insert valid mapping type)
- `tests/test_tinydb.py::test_insert_valid_mapping_type[memory]` (insert valid mapping type)
- `tests/test_tinydb.py::test_query_cache` (query cache)
- `tests/test_tinydb.py::test_remove[json]` (remove)
- `tests/test_tinydb.py::test_remove[memory]` (remove)
- `tests/test_tinydb.py::test_search[json]` (search)
- `tests/test_tinydb.py::test_search[memory]` (search)
- `tests/test_tinydb.py::test_search_no_results_cache[json]` (search no results cache)
- `tests/test_tinydb.py::test_search_no_results_cache[memory]` (search no results cache)
- `tests/test_tinydb.py::test_search_path[json]` (search path)
- `tests/test_tinydb.py::test_search_path[memory]` (search path)
- `tests/test_tinydb.py::test_update[json]` (update)
- `tests/test_tinydb.py::test_update[memory]` (update)
- `tests/test_tinydb.py::test_update_all[json]` (update all)
- `tests/test_tinydb.py::test_update_all[memory]` (update all)
- `tests/test_tinydb.py::test_update_ids[json]` (update ids)
- `tests/test_tinydb.py::test_update_ids[memory]` (update ids)
- `tests/test_tinydb.py::test_update_multiple[json]` (update multiple)
- `tests/test_tinydb.py::test_update_multiple[memory]` (update multiple)
- `tests/test_tinydb.py::test_update_multiple_operation[json]` (update multiple operation)
- `tests/test_tinydb.py::test_update_multiple_operation[memory]` (update multiple operation)
- `tests/test_tinydb.py::test_update_transform[json]` (update transform)
- `tests/test_tinydb.py::test_update_transform[memory]` (update transform)
- `tests/test_tinydb.py::test_upsert[json]` (upsert)
- `tests/test_tinydb.py::test_upsert[memory]` (upsert)
- `tests/test_utils.py::test_lru_cache` (lru cache)
- `tests/test_utils.py::test_lru_cache_clear` (lru cache clear)
- `tests/test_utils.py::test_lru_cache_delete` (lru cache delete)
- `tests/test_utils.py::test_lru_cache_get` (lru cache get)
- `tests/test_utils.py::test_lru_cache_set_multiple` (lru cache set multiple)
- `tests/test_utils.py::test_lru_cache_set_update` (lru cache set update)
- `tests/test_utils.py::test_lru_cache_unlimited` (lru cache unlimited)
- `tests/test_utils.py::test_lru_cache_unlimited_explicit` (lru cache unlimited explicit)

All other 151 tests in the suite must keep passing. Only change `tinydb/utils.py`.
