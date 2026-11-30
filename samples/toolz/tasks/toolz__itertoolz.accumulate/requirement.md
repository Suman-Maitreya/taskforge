# Implement `accumulate`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `accumulate` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def accumulate(binop, seq, initial=no_default):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Repeatedly apply binary function to a sequence, accumulating results
>
> >>> from operator import add, mul
> >>> list(accumulate(add, [1, 2, 3, 4, 5]))
> [1, 3, 6, 10, 15]
> >>> list(accumulate(mul, [1, 2, 3, 4, 5]))
> [1, 2, 6, 24, 120]
>
> Accumulate is similar to ``reduce`` and is good for making functions like
> cumulative sum:
>
> >>> from functools import partial, reduce
> >>> sum    = partial(reduce, add)
> >>> cumsum = partial(accumulate, add)
>
> Accumulate also takes an optional argument that will be used as the first
> value. This is similar to reduce.
>
> >>> list(accumulate(add, [1, 2, 3], -1))
> [-1, 0, 2, 5]
> >>> list(accumulate(add, [], 1))
> [1]
>
> See Also:
>     itertools.accumulate :  In standard itertools for Python 3.2+

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_accumulate` (accumulate)
- `toolz/tests/test_itertoolz.py::test_accumulate_works_on_consumable_iterables` (accumulate works on consumable iterables)

All other 185 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
