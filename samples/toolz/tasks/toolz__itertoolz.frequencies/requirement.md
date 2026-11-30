# Implement `frequencies`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `frequencies` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def frequencies(seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Find number of occurrences of each value in seq
>
> >>> frequencies(['cat', 'cat', 'ox', 'pig', 'pig', 'cat'])  #doctest: +SKIP
> {'cat': 3, 'ox': 1, 'pig': 2}
>
> See Also:
>     countby
>     groupby

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_frequencies` (frequencies)
- `toolz/tests/test_recipes.py::test_countby` (countby)

All other 185 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
