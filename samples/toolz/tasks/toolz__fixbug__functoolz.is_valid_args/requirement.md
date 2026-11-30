# Fix a bug in `is_valid_args`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the function `is_valid_args` in `toolz/functoolz.py` no longer behaves as documented. 6 test(s) that exercise it now fail. The regression is a small change somewhere inside `is_valid_args`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_curried.py::test_reduce` (reduce)
- `toolz/tests/test_functoolz.py::test_curry_passes_errors` (curry passes errors)
- `toolz/tests/test_inspect_args.py::test_func_keyword` (func keyword)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_valid_py3` (introspect curry valid py3)
- `toolz/tests/test_inspect_args.py::test_is_valid` (is valid)
- `toolz/tests/test_inspect_args.py::test_is_valid_py3` (is valid py3)

## Acceptance criteria

- All the failing tests above pass.
- All other 181 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
