# Implement `LRUCache.__getitem__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/utils.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `LRUCache.__getitem__` in `tinydb/utils.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __getitem__(self, key) -> V:
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_utils.py::test_lru_cache` (lru cache)
- `tests/test_utils.py::test_lru_cache_set_update` (lru cache set update)

All other 202 tests in the suite must keep passing. Only change `tinydb/utils.py`.
