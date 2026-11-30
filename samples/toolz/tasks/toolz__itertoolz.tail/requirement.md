# Implement `tail`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `tail` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def tail(n, seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> The last n elements of a sequence
>
> >>> tail(2, [10, 20, 30, 40, 50])
> [40, 50]
>
> See Also:
>     drop
>     take

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_last` (last)
- `toolz/tests/test_itertoolz.py::test_tail` (tail)

All other 185 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
