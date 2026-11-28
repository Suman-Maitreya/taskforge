# Implement `CachingMiddleware.flush`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/middlewares.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `CachingMiddleware.flush` in `tinydb/middlewares.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def flush(self):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Flush all unwritten data to disk.

## Acceptance criteria

These 5 test(s) currently fail and must pass:

- `tests/test_middlewares.py::test_caching_flush` (caching flush)
- `tests/test_middlewares.py::test_caching_flush_manually` (caching flush manually)
- `tests/test_middlewares.py::test_caching_json_write` (caching json write)
- `tests/test_middlewares.py::test_caching_write` (caching write)
- `tests/test_middlewares.py::test_caching_write_many` (caching write many)

All other 199 tests in the suite must keep passing. Only change `tinydb/middlewares.py`.
