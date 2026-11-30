# Fix a bug in `InstanceProperty.__get__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `InstanceProperty.__get__` in `toolz/functoolz.py` no longer behaves as documented. 33 test(s) that exercise it now fail. The regression is a small change somewhere inside `InstanceProperty.__get__`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_curried.py::test_merge` (merge)
- `toolz/tests/test_curried.py::test_merge_with` (merge with)
- `toolz/tests/test_curried.py::test_reduce` (reduce)
- `toolz/tests/test_curried.py::test_sorted` (sorted)
- `toolz/tests/test_curried.py::test_take` (take)
- `toolz/tests/test_curried_doctests.py::test_doctests` (doctests)
- `toolz/tests/test_functoolz.py::test_compose_annotations` (compose annotations)
- `toolz/tests/test_functoolz.py::test_compose_metadata` (compose metadata)
- `toolz/tests/test_functoolz.py::test_curry_attributes_writable` (curry attributes writable)
- `toolz/tests/test_functoolz.py::test_curry_call` (curry call)
- `toolz/tests/test_functoolz.py::test_curry_comparable` (curry comparable)
- `toolz/tests/test_functoolz.py::test_curry_docstring` (curry docstring)
- `toolz/tests/test_functoolz.py::test_curry_doesnot_transmogrify` (curry doesnot transmogrify)
- `toolz/tests/test_functoolz.py::test_curry_is_like_partial` (curry is like partial)
- `toolz/tests/test_functoolz.py::test_curry_kwargs` (curry kwargs)
- `toolz/tests/test_functoolz.py::test_curry_on_classmethods` (curry on classmethods)
- `toolz/tests/test_functoolz.py::test_curry_simple` (curry simple)
- `toolz/tests/test_functoolz.py::test_curry_subclassable` (curry subclassable)
- `toolz/tests/test_functoolz.py::test_curry_unknown_args` (curry unknown args)
- `toolz/tests/test_functoolz.py::test_excepts` (excepts)
- `toolz/tests/test_functoolz.py::test_memoize_curried` (memoize curried)
- `toolz/tests/test_functoolz.py::test_memoize_curry_cache` (memoize curry cache)
- `toolz/tests/test_functoolz.py::test_memoize_key` (memoize key)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_partial_py3` (introspect curry partial py3)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_py3` (introspect curry py3)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_valid_py3` (introspect curry valid py3)
- `toolz/tests/test_inspect_args.py::test_is_valid_curry` (is valid curry)
- `toolz/tests/test_serialization.py::test_curried_bad_qualname` (curried bad qualname)
- `toolz/tests/test_serialization.py::test_curried_exceptions` (curried exceptions)
- `toolz/tests/test_serialization.py::test_curried_qualname` (curried qualname)
- `toolz/tests/test_serialization.py::test_curry` (curry)
- `toolz/tests/test_serialization.py::test_flip` (flip)
- `toolz/tests/test_serialization.py::test_instanceproperty` (instanceproperty)

## Acceptance criteria

- All the failing tests above pass.
- All other 154 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
