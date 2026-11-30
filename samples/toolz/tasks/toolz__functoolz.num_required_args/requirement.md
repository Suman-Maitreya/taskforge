# Implement `num_required_args`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `num_required_args` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def num_required_args(func, sigspec=None):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this function and from the acceptance tests below.

## Acceptance criteria

These 18 test(s) currently fail and must pass:

- `toolz/tests/test_curried.py::test_curried_namespace` (curried namespace)
- `toolz/tests/test_curried.py::test_curried_operator` (curried operator)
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
- `toolz/tests/test_inspect_args.py::test_inspect_signature_property` (inspect signature property)
- `toolz/tests/test_inspect_args.py::test_inspect_wrapped_property` (inspect wrapped property)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_py3` (introspect curry py3)
- `toolz/tests/test_inspect_args.py::test_is_arity` (is arity)
- `toolz/tests/test_inspect_args.py::test_num_required_args` (num required args)
- `toolz/tests/test_signatures.py::test_for_coverage` (for coverage)

All other 169 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
