# Implement `pluck`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `pluck` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def pluck(ind, seqs, default=no_default):
```

## Expected behaviour

The docstring in the stub describes the contract:

> plucks an element or several elements from each item in a sequence.
>
> ``pluck`` maps ``itertoolz.get`` over a sequence and returns one or more
> elements of each item in the sequence.
>
> This is equivalent to running `map(curried.get(ind), seqs)`
>
> ``ind`` can be either a single string/index or a list of strings/indices.
> ``seqs`` should be sequence containing sequences or dicts.
>
> e.g.
>
> >>> data = [{'id': 1, 'name': 'Cheese'}, {'id': 2, 'name': 'Pies'}]
> >>> list(pluck('name', data))
> ['Cheese', 'Pies']
> >>> list(pluck([0, 1], [[1, 2, 3], [4, 5, 7]]))
> [(1, 2), (4, 5)]
>
> See Also:
>     get
>     map

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_pluck` (pluck)
- `toolz/tests/test_recipes.py::test_partitionby` (partitionby)

All other 185 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
