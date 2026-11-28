# Implement `Table.remove`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Table.remove` in `tinydb/table.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def remove(
        self,
        cond: Optional[QueryLike] = None,
        doc_ids: Optional[Iterable[int]] = None,
    ) -> List[int]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Remove all matching documents.
>
> :param cond: the condition to check against
> :param doc_ids: a list of document IDs
> :returns: a list containing the removed documents' ID

## Acceptance criteria

These 14 test(s) currently fail and must pass:

- `tests/test_storages.py::test_json_readwrite` (json readwrite)
- `tests/test_tables.py::test_lru_cache[json]` (lru cache)
- `tests/test_tables.py::test_lru_cache[memory]` (lru cache)
- `tests/test_tinydb.py::test_delete` (delete)
- `tests/test_tinydb.py::test_doc_ids_json` (doc ids json)
- `tests/test_tinydb.py::test_remove[json]` (remove)
- `tests/test_tinydb.py::test_remove[memory]` (remove)
- `tests/test_tinydb.py::test_remove_ids[json]` (remove ids)
- `tests/test_tinydb.py::test_remove_ids[memory]` (remove ids)
- `tests/test_tinydb.py::test_remove_multiple[json]` (remove multiple)
- `tests/test_tinydb.py::test_remove_multiple[memory]` (remove multiple)
- `tests/test_tinydb.py::test_remove_returns_ids[json]` (remove returns ids)
- `tests/test_tinydb.py::test_remove_returns_ids[memory]` (remove returns ids)
- `tests/test_tinydb.py::test_unique_ids` (unique ids)

All other 190 tests in the suite must keep passing. Only change `tinydb/table.py`.
