# Fix a bug in `join`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the function `join` in `toolz/itertoolz.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `join`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_itertoolz.py::test_left_outer_join` (left outer join)

## Acceptance criteria

- All the failing tests above pass.
- All other 186 tests in the suite keep passing.
- Only `toolz/itertoolz.py` is changed; the tests are not edited.
