# Implement `curry.__signature__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The method `curry.__signature__` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    @instanceproperty
    def __signature__(self):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 6 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_compose_annotations` (compose annotations)
- `toolz/tests/test_functoolz.py::test_memoize_curried` (memoize curried)
- `toolz/tests/test_inspect_args.py::test_introspect_builtin_modules` (introspect builtin modules)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_partial_py3` (introspect curry partial py3)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_py3` (introspect curry py3)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_valid_py3` (introspect curry valid py3)

All other 181 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
