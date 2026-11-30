# Implement `Compose.__init__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Compose.__init__` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __init__(self, funcs):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 7 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_complement` (complement)
- `toolz/tests/test_functoolz.py::test_compose` (compose)
- `toolz/tests/test_functoolz.py::test_compose_annotations` (compose annotations)
- `toolz/tests/test_functoolz.py::test_compose_left` (compose left)
- `toolz/tests/test_functoolz.py::test_compose_metadata` (compose metadata)
- `toolz/tests/test_serialization.py::test_complement` (complement)
- `toolz/tests/test_serialization.py::test_compose` (compose)

All other 180 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
