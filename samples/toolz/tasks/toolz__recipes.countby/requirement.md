# Implement `countby`

**Codebase:** toolz 1.2.0 · **File:** `toolz/recipes.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `countby` in `toolz/recipes.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def countby(key, seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Count elements of a collection by a key function
>
> >>> countby(len, ['cat', 'mouse', 'dog'])
> {3: 2, 5: 1}
>
> >>> def iseven(x): return x % 2 == 0
> >>> countby(iseven, [1, 2, 3])  # doctest:+SKIP
> {True: 1, False: 2}
>
> See Also:
>     groupby

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_recipes.py::test_countby` (countby)

All other 186 tests in the suite must keep passing. Only change `toolz/recipes.py`.
