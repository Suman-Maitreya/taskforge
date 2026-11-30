# Implement `excepts.__doc__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The method `excepts.__doc__` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    @instanceproperty(classval=__doc__)
    def __doc__(self):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_excepts` (excepts)

All other 186 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
