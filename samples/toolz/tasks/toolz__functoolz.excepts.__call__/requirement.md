# Implement `excepts.__call__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `excepts.__call__` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __call__(self, *args, **kwargs):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_excepts` (excepts)

All other 186 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
