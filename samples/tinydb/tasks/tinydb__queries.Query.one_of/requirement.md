# Implement `Query.one_of`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.one_of` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def one_of(self, items: List[Any]) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Check if the value is contained in a list or generator.
>
> >>> Query().f1.one_of(['value 1', 'value 2'])
>
> :param items: The list of items to check with

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `tests/test_queries.py::test_one_of` (one of)

All other 203 tests in the suite must keep passing. Only change `tinydb/queries.py`.
