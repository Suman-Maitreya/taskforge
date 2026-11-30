# Fix a bug in `_merge_sorted_binary_key`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the function `_merge_sorted_binary_key` in `toolz/itertoolz.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `_merge_sorted_binary_key`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_itertoolz.py::test_merge_sorted` (merge sorted)

## Acceptance criteria

- All the failing tests above pass.
- All other 186 tests in the suite keep passing.
- Only `toolz/itertoolz.py` is changed; the tests are not edited.
