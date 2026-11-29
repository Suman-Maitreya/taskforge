# Fix a bug in `LRUCache.set`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/utils.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `LRUCache.set` in `tinydb/utils.py` no longer behaves as documented. 4 test(s) that exercise it now fail. The regression is a small change somewhere inside `LRUCache.set`; the rest of the codebase is correct.

## Failing tests

- `tests/test_tables.py::test_query_cache_size[json]` (query cache size)
- `tests/test_tables.py::test_query_cache_size[memory]` (query cache size)
- `tests/test_utils.py::test_lru_cache` (lru cache)
- `tests/test_utils.py::test_lru_cache_get` (lru cache get)

## Acceptance criteria

- All the failing tests above pass.
- All other 200 tests in the suite keep passing.
- Only `tinydb/utils.py` is changed; the tests are not edited.
