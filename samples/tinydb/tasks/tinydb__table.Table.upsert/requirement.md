# Implement `Table.upsert`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Table.upsert` in `tinydb/table.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def upsert(self, document: Mapping, cond: Optional[QueryLike] = None) -> List[int]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Update documents, if they exist, insert them otherwise.
>
> Note: This will update *all* documents matching the query. Document
> argument can be a tinydb.table.Document object if you want to specify a
> doc_id.
>
> :param document: the document to insert or the fields to update
> :param cond: which document to look for, optional if you've passed a
> Document with a doc_id
> :returns: a list containing the updated documents' IDs

## Acceptance criteria

These 4 test(s) currently fail and must pass:

- `tests/test_tinydb.py::test_upsert[json]` (upsert)
- `tests/test_tinydb.py::test_upsert[memory]` (upsert)
- `tests/test_tinydb.py::test_upsert_by_id[json]` (upsert by id)
- `tests/test_tinydb.py::test_upsert_by_id[memory]` (upsert by id)

All other 200 tests in the suite must keep passing. Only change `tinydb/table.py`.
