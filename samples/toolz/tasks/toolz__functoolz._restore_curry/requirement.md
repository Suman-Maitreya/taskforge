# Implement `_restore_curry`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `_restore_curry` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def _restore_curry(cls, func, args, kwargs, userdict, is_decorated):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this function and from the acceptance tests below.

## Acceptance criteria

These 4 test(s) currently fail and must pass:

- `toolz/tests/test_serialization.py::test_curried_exceptions` (curried exceptions)
- `toolz/tests/test_serialization.py::test_curried_qualname` (curried qualname)
- `toolz/tests/test_serialization.py::test_curry` (curry)
- `toolz/tests/test_serialization.py::test_flip` (flip)

All other 183 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
