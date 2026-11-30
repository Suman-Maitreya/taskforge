# Implement `isdistinct`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `isdistinct` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def isdistinct(seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> All values in sequence are distinct
>
> >>> isdistinct([1, 2, 3])
> True
> >>> isdistinct([1, 2, 1])
> False
>
> >>> isdistinct("Hello")
> False
> >>> isdistinct("World")
> True

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_isdistinct` (isdistinct)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
