# Implement `nth`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `nth` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def nth(n, seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> The nth element in a sequence
>
> >>> nth(1, 'ABC')
> 'B'

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_nth` (nth)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
