# Fix a bug in `curry.__signature__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the method `curry.__signature__` in `toolz/functoolz.py` no longer behaves as documented. 5 test(s) that exercise it now fail. The regression is a small change somewhere inside `curry.__signature__`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_functoolz.py::test_compose_annotations` (compose annotations)
- `toolz/tests/test_inspect_args.py::test_introspect_builtin_modules` (introspect builtin modules)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_partial_py3` (introspect curry partial py3)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_py3` (introspect curry py3)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_valid_py3` (introspect curry valid py3)

## Acceptance criteria

- All the failing tests above pass.
- All other 182 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
