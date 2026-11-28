# Implement `CachingMiddleware.write`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/middlewares.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `CachingMiddleware.write` in `tinydb/middlewares.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def write(self, data):
        # Store data in cache
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 7 test(s) currently fail and must pass:

- `tests/test_middlewares.py::test_caching` (caching)
- `tests/test_middlewares.py::test_caching_flush` (caching flush)
- `tests/test_middlewares.py::test_caching_flush_manually` (caching flush manually)
- `tests/test_middlewares.py::test_caching_json_write` (caching json write)
- `tests/test_middlewares.py::test_caching_write` (caching write)
- `tests/test_middlewares.py::test_caching_write_many` (caching write many)
- `tests/test_middlewares.py::test_nested` (nested)

All other 197 tests in the suite must keep passing. Only change `tinydb/middlewares.py`.
