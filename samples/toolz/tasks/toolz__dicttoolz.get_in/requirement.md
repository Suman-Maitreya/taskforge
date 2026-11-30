# Implement `get_in`

**Codebase:** toolz 1.2.0 · **File:** `toolz/dicttoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `get_in` in `toolz/dicttoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def get_in(keys, coll, default=None, no_default=False):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Returns coll[i0][i1]...[iX] where [i0, i1, ..., iX]==keys.
>
> If coll[i0][i1]...[iX] cannot be found, returns ``default``, unless
> ``no_default`` is specified, then it raises KeyError or IndexError.
>
> ``get_in`` is a generalization of ``operator.getitem`` for nested data
> structures such as dictionaries and lists.
>
> >>> transaction = {'name': 'Alice',
> ...                'purchase': {'items': ['Apple', 'Orange'],
> ...                             'costs': [0.50, 1.25]},
> ...                'credit card': '5555-1234-1234-1234'}
> >>> get_in(['purchase', 'items', 0], transaction)
> 'Apple'
> >>> get_in(['name'], transaction)
> 'Alice'
> >>> get_in(['purchase', 'total'], transaction)
> >>> get_in(['purchase', 'items', 'apple'], transaction)
> >>> get_in(['purchase', 'items', 10], transaction)
> >>> get_in(['purchase', 'total'], transaction, 0)
> 0
> >>> get_in(['y'], {}, no_default=True)
> Traceback (most recent call last):
>     ...
> KeyError: 'y'
>
> See Also:
>     itertoolz.get
>     operator.getitem

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `toolz/tests/test_dicttoolz.py::test_get_in_raises_when_no_default_is_set` (get in raises when no default is set)
- `toolz/tests/test_dicttoolz.py::test_get_in_returns_default_for_a_missing_path` (get in returns default for a missing path)

All other 185 tests in the suite must keep passing. Only change `toolz/dicttoolz.py`.
