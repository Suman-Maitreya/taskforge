# Implement `Query.any`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Query.any` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def any(self, cond: Union[QueryInstance, List[Any]]) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Check if a condition is met by any document in a list,
> where a condition can also be a sequence (e.g. list).
>
> >>> Query().f1.any(Query().f2 == 1)
>
> Matches::
>
>     {'f1': [{'f2': 1}, {'f2': 0}]}
>
> >>> Query().f1.any([1, 2, 3])
>
> Matches::
>
>     {'f1': [1, 2]}
>     {'f1': [3, 4, 5]}
>
> :param cond: Either a query that at least one document has to match or
>              a list of which at least one document has to be contained
>              in the tested document.

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `tests/test_queries.py::test_any` (any)

All other 203 tests in the suite must keep passing. Only change `tinydb/queries.py`.
