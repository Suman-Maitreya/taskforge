# Implement `unique`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `unique` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def unique(seq, key=None):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Return only unique elements of a sequence
>
> >>> tuple(unique((1, 2, 3)))
> (1, 2, 3)
> >>> tuple(unique((1, 2, 1, 3)))
> (1, 2, 3)
>
> Uniqueness can be defined by key keyword
>
> >>> tuple(unique(['cat', 'mouse', 'dog', 'hen'], key=len))
> ('cat', 'mouse')

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_unique` (unique)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
