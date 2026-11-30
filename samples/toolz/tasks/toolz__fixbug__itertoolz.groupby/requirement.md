# Fix a bug in `groupby`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the function `groupby` in `toolz/itertoolz.py` no longer behaves as documented. 9 test(s) that exercise it now fail. The regression is a small change somewhere inside `groupby`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_itertoolz.py::test_groupby` (groupby)
- `toolz/tests/test_itertoolz.py::test_groupby_non_callable` (groupby non callable)
- `toolz/tests/test_itertoolz.py::test_join` (join)
- `toolz/tests/test_itertoolz.py::test_join_double_repeats` (join double repeats)
- `toolz/tests/test_itertoolz.py::test_join_missing_element` (join missing element)
- `toolz/tests/test_itertoolz.py::test_key_as_getter` (key as getter)
- `toolz/tests/test_itertoolz.py::test_left_outer_join` (left outer join)
- `toolz/tests/test_itertoolz.py::test_outer_join` (outer join)
- `toolz/tests/test_itertoolz.py::test_right_outer_join` (right outer join)

## Acceptance criteria

- All the failing tests above pass.
- All other 178 tests in the suite keep passing.
- Only `toolz/itertoolz.py` is changed; the tests are not edited.
