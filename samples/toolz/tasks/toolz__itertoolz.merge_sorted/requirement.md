# Implement `merge_sorted`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `merge_sorted` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def merge_sorted(*seqs, **kwargs):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Merge and sort a collection of sorted collections
>
> This works lazily and only keeps one value from each iterable in memory.
>
> >>> list(merge_sorted([1, 3, 5], [2, 4, 6]))
> [1, 2, 3, 4, 5, 6]
>
> >>> ''.join(merge_sorted('abc', 'abc', 'abc'))
> 'aaabbbccc'
>
> The "key" function used to sort the input may be passed as a keyword.
>
> >>> list(merge_sorted([2, 3], [1, 3], key=lambda x: x // 3))
> [2, 1, 3, 3]

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_merge_sorted` (merge sorted)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
