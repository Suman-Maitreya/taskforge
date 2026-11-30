# Fix a bug in `_get_factory`

**Codebase:** toolz 1.2.0 · **File:** `toolz/dicttoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `_get_factory` in `toolz/dicttoolz.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `_get_factory`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_dicttoolz.py::test_merge_kwarg_error_names_the_offending_keyword` (merge kwarg error names the offending keyword)

## Acceptance criteria

- All the failing tests above pass.
- All other 186 tests in the suite keep passing.
- Only `toolz/dicttoolz.py` is changed; the tests are not edited.
