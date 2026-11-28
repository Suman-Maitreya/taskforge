# Implement `Table.update_multiple`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Table.update_multiple` in `tinydb/table.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def update_multiple(
        self,
        updates: Iterable[
            Tuple[Union[Mapping, Callable[[Mapping], None]], QueryLike]
        ],
    ) -> List[int]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Update all matching documents to have a given set of fields.
>
> :returns: a list containing the updated document's ID

## Acceptance criteria

These 4 test(s) currently fail and must pass:

- `tests/test_tinydb.py::test_update_multiple[json]` (update multiple)
- `tests/test_tinydb.py::test_update_multiple[memory]` (update multiple)
- `tests/test_tinydb.py::test_update_multiple_operation[json]` (update multiple operation)
- `tests/test_tinydb.py::test_update_multiple_operation[memory]` (update multiple operation)

All other 200 tests in the suite must keep passing. Only change `tinydb/table.py`.
