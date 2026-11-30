# Fix a bug in `num_required_args`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the function `num_required_args` in `toolz/functoolz.py` no longer behaves as documented. 4 test(s) that exercise it now fail. The regression is a small change somewhere inside `num_required_args`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_curried.py::test_curried_namespace` (curried namespace)
- `toolz/tests/test_curried.py::test_curried_operator` (curried operator)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_py3` (introspect curry py3)
- `toolz/tests/test_inspect_args.py::test_num_required_args` (num required args)

## Acceptance criteria

- All the failing tests above pass.
- All other 183 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
