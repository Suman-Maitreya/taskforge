# Implement `peekn`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `peekn` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def peekn(n, seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Retrieve the next n elements of a sequence
>
> Returns a tuple of the first n elements and an iterable equivalent
> to the original, still having the elements retrieved.
>
> >>> seq = [0, 1, 2, 3, 4]
> >>> first_two, seq = peekn(2, seq)
> >>> first_two
> (0, 1)
> >>> list(seq)
> [0, 1, 2, 3, 4]

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_peekn` (peekn)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
