# Fix a bug in `CachingMiddleware.flush`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/middlewares.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `CachingMiddleware.flush` in `tinydb/middlewares.py` no longer behaves as documented. 3 test(s) that exercise it now fail. The regression is a small change somewhere inside `CachingMiddleware.flush`; the rest of the codebase is correct.

## Failing tests

- `tests/test_middlewares.py::test_caching_flush_manually` (caching flush manually)
- `tests/test_middlewares.py::test_caching_json_write` (caching json write)
- `tests/test_middlewares.py::test_caching_write` (caching write)

## Acceptance criteria

- All the failing tests above pass.
- All other 201 tests in the suite keep passing.
- Only `tinydb/middlewares.py` is changed; the tests are not edited.
