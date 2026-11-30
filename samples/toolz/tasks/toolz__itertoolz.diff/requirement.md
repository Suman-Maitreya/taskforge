# Implement `diff`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The function `diff` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def diff(*seqs, **kwargs):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Return those items that differ between sequences
>
> >>> list(diff([1, 2, 3], [1, 2, 10, 100]))
> [(3, 10)]
>
> Shorter sequences may be padded with a ``default`` value:
>
> >>> list(diff([1, 2, 3], [1, 2, 10, 100], default=None))
> [(3, 10), (None, 100)]
>
> A ``key`` function may also be applied to each item to use during
> comparisons:
>
> >>> list(diff(['apples', 'bananas'], ['Apples', 'Oranges'], key=str.lower))
> [('bananas', 'Oranges')]

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_diff` (diff)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
