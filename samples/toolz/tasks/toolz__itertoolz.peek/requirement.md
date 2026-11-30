# Implement `peek`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `peek` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def peek(seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Retrieve the next element of a sequence
>
> Returns the first element and an iterable equivalent to the original
> sequence, still having the element retrieved.
>
> >>> seq = [0, 1, 2, 3, 4]
> >>> first, seq = peek(seq)
> >>> first
> 0
> >>> list(seq)
> [0, 1, 2, 3, 4]

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_peek` (peek)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
