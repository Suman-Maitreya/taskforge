# Implement `count`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `count` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def count(seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Count the number of items in seq
>
> Like the builtin ``len`` but works on lazy sequences.
>
> Not to be confused with ``itertools.count``
>
> See also:
>     len

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_count` (count)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
