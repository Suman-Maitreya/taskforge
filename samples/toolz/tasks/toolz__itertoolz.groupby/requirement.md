# Implement `groupby`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `groupby` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def groupby(key, seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Group a collection by a key function
>
> >>> names = ['Alice', 'Bob', 'Charlie', 'Dan', 'Edith', 'Frank']
> >>> groupby(len, names)  # doctest: +SKIP
> {3: ['Bob', 'Dan'], 5: ['Alice', 'Edith', 'Frank'], 7: ['Charlie']}
>
> >>> iseven = lambda x: x % 2 == 0
> >>> groupby(iseven, [1, 2, 3, 4, 5, 6, 7, 8])  # doctest: +SKIP
> {False: [1, 3, 5, 7], True: [2, 4, 6, 8]}
>
> Non-callable keys imply grouping on a member.
>
> >>> groupby('gender', [{'name': 'Alice', 'gender': 'F'},
> ...                    {'name': 'Bob', 'gender': 'M'},
> ...                    {'name': 'Charlie', 'gender': 'M'}]) # doctest:+SKIP
> {'F': [{'gender': 'F', 'name': 'Alice'}],
>  'M': [{'gender': 'M', 'name': 'Bob'},
>        {'gender': 'M', 'name': 'Charlie'}]}
>
> Not to be confused with ``itertools.groupby``
>
> See Also:
>     countby

## Acceptance criteria

These 9 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_groupby` (groupby)
- `toolz/tests/test_itertoolz.py::test_groupby_non_callable` (groupby non callable)
- `toolz/tests/test_itertoolz.py::test_join` (join)
- `toolz/tests/test_itertoolz.py::test_join_double_repeats` (join double repeats)
- `toolz/tests/test_itertoolz.py::test_join_missing_element` (join missing element)
- `toolz/tests/test_itertoolz.py::test_key_as_getter` (key as getter)
- `toolz/tests/test_itertoolz.py::test_left_outer_join` (left outer join)
- `toolz/tests/test_itertoolz.py::test_outer_join` (outer join)
- `toolz/tests/test_itertoolz.py::test_right_outer_join` (right outer join)

All other 178 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
