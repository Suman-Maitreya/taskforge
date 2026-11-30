# Implement `topk`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `topk` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def topk(k, seq, key=None):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Find the k largest elements of a sequence
>
> Operates lazily in ``n*log(k)`` time
>
> >>> topk(2, [1, 100, 10, 1000])
> (1000, 100)
>
> Use a key function to change sorted order
>
> >>> topk(2, ['Alice', 'Bob', 'Charlie', 'Dan'], key=len)
> ('Charlie', 'Alice')
>
> See also:
>     heapq.nlargest

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_topk` (topk)
- `toolz/tests/test_itertoolz.py::test_topk_is_stable` (topk is stable)

All other 185 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
