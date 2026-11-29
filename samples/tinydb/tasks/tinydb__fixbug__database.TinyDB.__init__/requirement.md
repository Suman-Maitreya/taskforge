# Fix a bug in `TinyDB.__init__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/database.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `TinyDB.__init__` in `tinydb/database.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `TinyDB.__init__`; the rest of the codebase is correct.

## Failing tests

- `tests/test_middlewares.py::test_caching_json_write` (caching json write)

## Acceptance criteria

- All the failing tests above pass.
- All other 203 tests in the suite keep passing.
- Only `tinydb/database.py` is changed; the tests are not edited.
