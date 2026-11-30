# Implement `juxt.__init__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `juxt.__init__` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __init__(self, *funcs):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_juxt_generator_input` (juxt generator input)
- `toolz/tests/test_serialization.py::test_juxt` (juxt)

All other 185 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
