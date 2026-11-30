# Implement `get`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The function `get` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def get(ind, seq, default=no_default):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Get element in a sequence or dict
>
> Provides standard indexing
>
> >>> get(1, 'ABC')       # Same as 'ABC'[1]
> 'B'
>
> Pass a list to get multiple values
>
> >>> get([1, 2], 'ABC')  # ('ABC'[1], 'ABC'[2])
> ('B', 'C')
>
> Works on any value that supports indexing/getitem
> For example here we see that it works with dictionaries
>
> >>> phonebook = {'Alice':  '555-1234',
> ...              'Bob':    '555-5678',
> ...              'Charlie':'555-9999'}
> >>> get('Alice', phonebook)
> '555-1234'
>
> >>> get(['Alice', 'Bob'], phonebook)
> ('555-1234', '555-5678')
>
> Provide a default for missing values
>
> >>> get(['Alice', 'Dennis'], phonebook, None)
> ('555-1234', None)
>
> See Also:
>     pluck

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_get` (get)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
