# Fix a bug in `LRUCache.__getitem__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/utils.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `LRUCache.__getitem__` in `tinydb/utils.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `LRUCache.__getitem__`; the rest of the codebase is correct.

## Failing tests

- `tests/test_utils.py::test_lru_cache` (lru cache)
- `tests/test_utils.py::test_lru_cache_set_update` (lru cache set update)

## Acceptance criteria

- All the failing tests above pass.
- All other 202 tests in the suite keep passing.
- Only `tinydb/utils.py` is changed; the tests are not edited.
