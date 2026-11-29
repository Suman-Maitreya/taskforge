# Fix a bug in `Query.matches`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Query.matches` in `tinydb/queries.py` no longer behaves as documented. 4 test(s) that exercise it now fail. The regression is a small change somewhere inside `Query.matches`; the rest of the codebase is correct.

## Failing tests

- `tests/test_queries.py::test_all` (all)
- `tests/test_queries.py::test_any` (any)
- `tests/test_queries.py::test_has` (has)
- `tests/test_queries.py::test_regex` (regex)

## Acceptance criteria

- All the failing tests above pass.
- All other 200 tests in the suite keep passing.
- Only `tinydb/queries.py` is changed; the tests are not edited.
