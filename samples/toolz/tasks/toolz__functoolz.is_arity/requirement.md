# Implement `is_arity`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `is_arity` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def is_arity(n, func, sigspec=None):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Does a function have only n positional arguments?
>
> This function relies on introspection and does not call the function.
> Returns None if validity can't be determined.
>
> >>> def f(x):
> ...     return x
> >>> is_arity(1, f)
> True
> >>> def g(x, y=1):
> ...     return x + y
> >>> is_arity(1, g)
> False

## Acceptance criteria

These 13 test(s) currently fail and must pass:

- `toolz/tests/test_curried_doctests.py::test_doctests` (doctests)
- `toolz/tests/test_functoolz.py::test_memoize` (memoize)
- `toolz/tests/test_functoolz.py::test_memoize_curried` (memoize curried)
- `toolz/tests/test_functoolz.py::test_memoize_curry_cache` (memoize curry cache)
- `toolz/tests/test_functoolz.py::test_memoize_key` (memoize key)
- `toolz/tests/test_functoolz.py::test_memoize_key_signature` (memoize key signature)
- `toolz/tests/test_functoolz.py::test_memoize_kwargs` (memoize kwargs)
- `toolz/tests/test_functoolz.py::test_memoize_on_classmethods` (memoize on classmethods)
- `toolz/tests/test_functoolz.py::test_memoize_partial` (memoize partial)
- `toolz/tests/test_functoolz.py::test_memoize_wrapped` (memoize wrapped)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_py3` (introspect curry py3)
- `toolz/tests/test_inspect_args.py::test_is_arity` (is arity)
- `toolz/tests/test_signatures.py::test_for_coverage` (for coverage)

All other 174 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
