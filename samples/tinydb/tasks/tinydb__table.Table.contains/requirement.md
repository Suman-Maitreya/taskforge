# Implement `Table.contains`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Table.contains` in `tinydb/table.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def contains(
        self,
        cond: Optional[QueryLike] = None,
        doc_id: Optional[int] = None
    ) -> bool:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Check whether the database contains a document matching a query or
> an ID.
>
> If ``doc_id`` is set, it checks if the db contains the specified ID.
>
> :param cond: the condition use
> :param doc_id: the document ID to look for

## Acceptance criteria

These 8 test(s) currently fail and must pass:

- `tests/test_storages.py::test_yaml` (yaml)
- `tests/test_tinydb.py::test_contains[json]` (contains)
- `tests/test_tinydb.py::test_contains[memory]` (contains)
- `tests/test_tinydb.py::test_contains_ids[json]` (contains ids)
- `tests/test_tinydb.py::test_contains_ids[memory]` (contains ids)
- `tests/test_tinydb.py::test_doc_ids_json` (doc ids json)
- `tests/test_tinydb.py::test_insert_multiple[json]` (insert multiple)
- `tests/test_tinydb.py::test_insert_multiple[memory]` (insert multiple)

All other 196 tests in the suite must keep passing. Only change `tinydb/table.py`.
