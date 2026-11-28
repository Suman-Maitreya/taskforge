# Fix a bug in `Table.contains`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Table.contains` in `tinydb/table.py` no longer behaves as documented. 5 test(s) that exercise it now fail. The regression is a small change somewhere inside `Table.contains`; the rest of the codebase is correct.

## Failing tests

- `tests/test_storages.py::test_yaml` (yaml)
- `tests/test_tinydb.py::test_contains[json]` (contains)
- `tests/test_tinydb.py::test_contains[memory]` (contains)
- `tests/test_tinydb.py::test_insert_multiple[json]` (insert multiple)
- `tests/test_tinydb.py::test_insert_multiple[memory]` (insert multiple)

## Acceptance criteria

- All the failing tests above pass.
- All other 199 tests in the suite keep passing.
- Only `tinydb/table.py` is changed; the tests are not edited.
