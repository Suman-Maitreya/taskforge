# Implement `Table.get`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The method `Table.get` in `tinydb/table.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def get(
        self,
        cond: Optional[QueryLike] = None,
        doc_id: Optional[int] = None,
        doc_ids: Optional[List] = None
    ) -> Optional[Union[Document, List[Document]]]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Get exactly one document specified by a query or a document ID.
> However, if multiple document IDs are given then returns all
> documents in a list.
>
> Returns ``None`` if the document doesn't exist.
>
> :param cond: the condition to check against
> :param doc_id: the document's ID
> :param doc_ids: the document's IDs(multiple)
>
> :returns: the document(s) or ``None``

## Acceptance criteria

These 39 test(s) currently fail and must pass:

- `tests/test_operations.py::test_add_int[json]` (add int)
- `tests/test_operations.py::test_add_int[memory]` (add int)
- `tests/test_operations.py::test_add_str[json]` (add str)
- `tests/test_operations.py::test_add_str[memory]` (add str)
- `tests/test_operations.py::test_decrement[json]` (decrement)
- `tests/test_operations.py::test_decrement[memory]` (decrement)
- `tests/test_operations.py::test_delete[json]` (delete)
- `tests/test_operations.py::test_delete[memory]` (delete)
- `tests/test_operations.py::test_increment[json]` (increment)
- `tests/test_operations.py::test_increment[memory]` (increment)
- `tests/test_operations.py::test_set[json]` (set)
- `tests/test_operations.py::test_set[memory]` (set)
- `tests/test_operations.py::test_subtract[json]` (subtract)
- `tests/test_operations.py::test_subtract[memory]` (subtract)
- `tests/test_storages.py::test_json_read` (json read)
- `tests/test_storages.py::test_json_readwrite` (json readwrite)
- `tests/test_storages.py::test_yaml` (yaml)
- `tests/test_tables.py::test_one_table[json]` (one table)
- `tests/test_tables.py::test_one_table[memory]` (one table)
- `tests/test_tinydb.py::test_contains[json]` (contains)
- `tests/test_tinydb.py::test_contains[memory]` (contains)
- `tests/test_tinydb.py::test_contains_ids[json]` (contains ids)
- `tests/test_tinydb.py::test_contains_ids[memory]` (contains ids)
- `tests/test_tinydb.py::test_custom_mapping_type_with_json` (custom mapping type with json)
- `tests/test_tinydb.py::test_doc_ids_json` (doc ids json)
- `tests/test_tinydb.py::test_get[json]` (get)
- `tests/test_tinydb.py::test_get[memory]` (get)
- `tests/test_tinydb.py::test_get_idempotent[json]` (get idempotent)
- `tests/test_tinydb.py::test_get_idempotent[memory]` (get idempotent)
- `tests/test_tinydb.py::test_get_ids[json]` (get ids)
- `tests/test_tinydb.py::test_get_ids[memory]` (get ids)
- `tests/test_tinydb.py::test_get_multiple_ids[json]` (get multiple ids)
- `tests/test_tinydb.py::test_get_multiple_ids[memory]` (get multiple ids)
- `tests/test_tinydb.py::test_insert_multiple[json]` (insert multiple)
- `tests/test_tinydb.py::test_insert_multiple[memory]` (insert multiple)
- `tests/test_tinydb.py::test_insert_multiple_with_doc_ids[json]` (insert multiple with doc ids)
- `tests/test_tinydb.py::test_insert_multiple_with_doc_ids[memory]` (insert multiple with doc ids)
- `tests/test_tinydb.py::test_upsert_by_id[json]` (upsert by id)
- `tests/test_tinydb.py::test_upsert_by_id[memory]` (upsert by id)

All other 165 tests in the suite must keep passing. Only change `tinydb/table.py`.
