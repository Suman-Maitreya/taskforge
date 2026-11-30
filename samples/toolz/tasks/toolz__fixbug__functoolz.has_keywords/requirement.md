# Fix a bug in `has_keywords`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `has_keywords` in `toolz/functoolz.py` no longer behaves as documented. 7 test(s) that exercise it now fail. The regression is a small change somewhere inside `has_keywords`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_curried.py::test_curried_namespace` (curried namespace)
- `toolz/tests/test_curried.py::test_curried_operator` (curried operator)
- `toolz/tests/test_functoolz.py::test_memoize_key_signature` (memoize key signature)
- `toolz/tests/test_functoolz.py::test_memoize_kwargs` (memoize kwargs)
- `toolz/tests/test_inspect_args.py::test_has_keywords` (has keywords)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_py3` (introspect curry py3)
- `toolz/tests/test_inspect_args.py::test_is_arity` (is arity)

## Acceptance criteria

- All the failing tests above pass.
- All other 180 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
