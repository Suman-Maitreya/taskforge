# Fix a bug in `Table._get_next_id`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `Table._get_next_id` in `tinydb/table.py` no longer behaves as documented. 7 test(s) that exercise it now fail. The regression is a small change somewhere inside `Table._get_next_id`; the rest of the codebase is correct.

## Failing tests

- `tests/test_storages.py::test_json_read` (json read)
- `tests/test_tinydb.py::test_insert_on_existing_db` (insert on existing db)
- `tests/test_tinydb.py::test_insert_with_doc_id[json]` (insert with doc id)
- `tests/test_tinydb.py::test_insert_with_doc_id[memory]` (insert with doc id)
- `tests/test_tinydb.py::test_lastid_after_open` (lastid after open)
- `tests/test_tinydb.py::test_upsert_by_id[json]` (upsert by id)
- `tests/test_tinydb.py::test_upsert_by_id[memory]` (upsert by id)

## Acceptance criteria

- All the failing tests above pass.
- All other 197 tests in the suite keep passing.
- Only `tinydb/table.py` is changed; the tests are not edited.
