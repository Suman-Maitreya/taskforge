# Fix a bug in `JSONStorage.__init__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/storages.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `JSONStorage.__init__` in `tinydb/storages.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `JSONStorage.__init__`; the rest of the codebase is correct.

## Failing tests

- `tests/test_storages.py::test_json_read` (json read)

## Acceptance criteria

- All the failing tests above pass.
- All other 203 tests in the suite keep passing.
- Only `tinydb/storages.py` is changed; the tests are not edited.
