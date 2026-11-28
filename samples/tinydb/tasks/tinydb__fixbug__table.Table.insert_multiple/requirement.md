# Fix a bug in `Table.insert_multiple`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the method `Table.insert_multiple` in `tinydb/table.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `Table.insert_multiple`; the rest of the codebase is correct.

## Failing tests

- `tests/test_tinydb.py::test_insert_multiple_with_doc_ids[json]` (insert multiple with doc ids)
- `tests/test_tinydb.py::test_insert_multiple_with_doc_ids[memory]` (insert multiple with doc ids)

## Acceptance criteria

- All the failing tests above pass.
- All other 202 tests in the suite keep passing.
- Only `tinydb/table.py` is changed; the tests are not edited.
