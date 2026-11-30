# Implement `curry.__reduce__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The method `curry.__reduce__` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __reduce__(self):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 5 test(s) currently fail and must pass:

- `toolz/tests/test_serialization.py::test_curried_bad_qualname` (curried bad qualname)
- `toolz/tests/test_serialization.py::test_curried_exceptions` (curried exceptions)
- `toolz/tests/test_serialization.py::test_curried_qualname` (curried qualname)
- `toolz/tests/test_serialization.py::test_curry` (curry)
- `toolz/tests/test_serialization.py::test_flip` (flip)

All other 182 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
