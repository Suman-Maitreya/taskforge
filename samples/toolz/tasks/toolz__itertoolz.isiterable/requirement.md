# Implement `isiterable`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `isiterable` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def isiterable(x):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Is x iterable?
>
> >>> isiterable([1, 2, 3])
> True
> >>> isiterable('abc')
> True
> >>> isiterable(5)
> False

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_isiterable` (isiterable)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
