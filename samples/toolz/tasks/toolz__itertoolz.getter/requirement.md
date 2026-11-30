# Implement `getter`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `getter` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def getter(index):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this function and from the acceptance tests below.

## Acceptance criteria

These 8 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_getter` (getter)
- `toolz/tests/test_itertoolz.py::test_groupby_non_callable` (groupby non callable)
- `toolz/tests/test_itertoolz.py::test_key_as_getter` (key as getter)
- `toolz/tests/test_itertoolz.py::test_pluck` (pluck)
- `toolz/tests/test_itertoolz.py::test_reduceby` (reduceby)
- `toolz/tests/test_itertoolz.py::test_topk` (topk)
- `toolz/tests/test_recipes.py::test_countby` (countby)
- `toolz/tests/test_recipes.py::test_partitionby` (partitionby)

All other 179 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
