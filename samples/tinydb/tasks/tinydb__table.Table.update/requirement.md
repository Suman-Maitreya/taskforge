# Implement `Table.update`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/table.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The method `Table.update` in `tinydb/table.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def update(
        self,
        fields: Union[Mapping, Callable[[Mapping], None]],
        cond: Optional[QueryLike] = None,
        doc_ids: Optional[Iterable[int]] = None,
    ) -> List[int]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Update all matching documents to have a given set of fields.
>
> :param fields: the fields that the matching documents will have
>                or a method that will update the documents
> :param cond: which documents to update
> :param doc_ids: a list of document IDs
> :returns: a list containing the updated document's ID

## Acceptance criteria

These 31 test(s) currently fail and must pass:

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
- `tests/test_storages.py::test_yaml` (yaml)
- `tests/test_tinydb.py::test_custom_mapping_type_with_json` (custom mapping type with json)
- `tests/test_tinydb.py::test_doc_ids_json` (doc ids json)
- `tests/test_tinydb.py::test_update[json]` (update)
- `tests/test_tinydb.py::test_update[memory]` (update)
- `tests/test_tinydb.py::test_update_all[json]` (update all)
- `tests/test_tinydb.py::test_update_all[memory]` (update all)
- `tests/test_tinydb.py::test_update_ids[json]` (update ids)
- `tests/test_tinydb.py::test_update_ids[memory]` (update ids)
- `tests/test_tinydb.py::test_update_returns_ids[json]` (update returns ids)
- `tests/test_tinydb.py::test_update_returns_ids[memory]` (update returns ids)
- `tests/test_tinydb.py::test_update_transform[json]` (update transform)
- `tests/test_tinydb.py::test_update_transform[memory]` (update transform)
- `tests/test_tinydb.py::test_upsert[json]` (upsert)
- `tests/test_tinydb.py::test_upsert[memory]` (upsert)
- `tests/test_tinydb.py::test_upsert_by_id[json]` (upsert by id)
- `tests/test_tinydb.py::test_upsert_by_id[memory]` (upsert by id)

All other 173 tests in the suite must keep passing. Only change `tinydb/table.py`.
