# Fix a bug in `CachingMiddleware.write`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/middlewares.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `CachingMiddleware.write` in `tinydb/middlewares.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `CachingMiddleware.write`; the rest of the codebase is correct.

## Failing tests

- `tests/test_middlewares.py::test_caching_flush` (caching flush)
- `tests/test_middlewares.py::test_caching_write_many` (caching write many)

## Acceptance criteria

- All the failing tests above pass.
- All other 202 tests in the suite keep passing.
- Only `tinydb/middlewares.py` is changed; the tests are not edited.
