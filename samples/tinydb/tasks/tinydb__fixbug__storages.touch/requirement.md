# Fix a bug in `touch`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/storages.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `touch` in `tinydb/storages.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `touch`; the rest of the codebase is correct.

## Failing tests

- `tests/test_storages.py::test_create_dirs` (create dirs)

## Acceptance criteria

- All the failing tests above pass.
- All other 203 tests in the suite keep passing.
- Only `tinydb/storages.py` is changed; the tests are not edited.
