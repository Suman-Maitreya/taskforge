# Implement `curry.__call__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `curry.__call__` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __call__(self, *args, **kwargs):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 35 test(s) currently fail and must pass:

- `toolz/tests/test_curried.py::test_merge` (merge)
- `toolz/tests/test_curried.py::test_merge_with` (merge with)
- `toolz/tests/test_curried.py::test_merge_with_list` (merge with list)
- `toolz/tests/test_curried.py::test_reduce` (reduce)
- `toolz/tests/test_curried.py::test_sorted` (sorted)
- `toolz/tests/test_curried.py::test_take` (take)
- `toolz/tests/test_curried_doctests.py::test_doctests` (doctests)
- `toolz/tests/test_functoolz.py::test_curry_bind` (curry bind)
- `toolz/tests/test_functoolz.py::test_curry_call` (curry call)
- `toolz/tests/test_functoolz.py::test_curry_comparable` (curry comparable)
- `toolz/tests/test_functoolz.py::test_curry_docstring` (curry docstring)
- `toolz/tests/test_functoolz.py::test_curry_doesnot_transmogrify` (curry doesnot transmogrify)
- `toolz/tests/test_functoolz.py::test_curry_is_like_partial` (curry is like partial)
- `toolz/tests/test_functoolz.py::test_curry_kwargs` (curry kwargs)
- `toolz/tests/test_functoolz.py::test_curry_on_classmethods` (curry on classmethods)
- `toolz/tests/test_functoolz.py::test_curry_passes_errors` (curry passes errors)
- `toolz/tests/test_functoolz.py::test_curry_simple` (curry simple)
- `toolz/tests/test_functoolz.py::test_curry_subclassable` (curry subclassable)
- `toolz/tests/test_functoolz.py::test_curry_unknown_args` (curry unknown args)
- `toolz/tests/test_functoolz.py::test_flip` (flip)
- `toolz/tests/test_functoolz.py::test_memoize` (memoize)
- `toolz/tests/test_functoolz.py::test_memoize_curried` (memoize curried)
- `toolz/tests/test_functoolz.py::test_memoize_curry_cache` (memoize curry cache)
- `toolz/tests/test_functoolz.py::test_memoize_key` (memoize key)
- `toolz/tests/test_functoolz.py::test_memoize_key_signature` (memoize key signature)
- `toolz/tests/test_functoolz.py::test_memoize_kwargs` (memoize kwargs)
- `toolz/tests/test_functoolz.py::test_memoize_on_classmethods` (memoize on classmethods)
- `toolz/tests/test_functoolz.py::test_memoize_partial` (memoize partial)
- `toolz/tests/test_functoolz.py::test_memoize_wrapped` (memoize wrapped)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_partial_py3` (introspect curry partial py3)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_valid_py3` (introspect curry valid py3)
- `toolz/tests/test_inspect_args.py::test_is_valid_curry` (is valid curry)
- `toolz/tests/test_serialization.py::test_curried_qualname` (curried qualname)
- `toolz/tests/test_serialization.py::test_curry` (curry)
- `toolz/tests/test_serialization.py::test_flip` (flip)

All other 152 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
