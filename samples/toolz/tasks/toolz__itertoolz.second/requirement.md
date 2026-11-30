# Implement `second`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `second` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def second(seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> The second element in a sequence
>
> >>> second('ABC')
> 'B'

## Acceptance criteria

These 5 test(s) currently fail and must pass:

- `toolz/tests/test_curried.py::test_sorted` (sorted)
- `toolz/tests/test_itertoolz.py::test_join` (join)
- `toolz/tests/test_itertoolz.py::test_join_double_repeats` (join double repeats)
- `toolz/tests/test_itertoolz.py::test_join_missing_element` (join missing element)
- `toolz/tests/test_itertoolz.py::test_second` (second)

All other 182 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
