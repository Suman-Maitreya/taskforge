# Implement `Query.test`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.test` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def test(self, func: Callable[[Mapping], bool], *args) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Run a user-defined test function against a dict value.
>
> >>> def test_func(val):
> ...     return val == 42
> ...
> >>> Query().f1.test(test_func)
>
> .. warning::
>
>     The test function provided needs to be deterministic (returning the
>     same value when provided with the same arguments), otherwise this
>     may mess up the query cache that :class:`~tinydb.table.Table`
>     implements.
>
> :param func: The function to call, passing the dict as the first
>              argument
> :param args: Additional arguments to pass to the test function

## Acceptance criteria

These 3 test(s) currently fail and must pass:

- `tests/test_queries.py::test_custom` (custom)
- `tests/test_queries.py::test_custom_with_params` (custom with params)
- `tests/test_queries.py::test_has` (has)

All other 201 tests in the suite must keep passing. Only change `tinydb/queries.py`.
