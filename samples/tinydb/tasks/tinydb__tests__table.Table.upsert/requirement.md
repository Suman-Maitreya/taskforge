# Write tests for `Table.upsert`

**Codebase:** tinydb 4.8.2 · **File under test:** `tinydb/table.py` · **Type:** write tests

## Background

The tests that covered the method `Table.upsert` have been deleted from `tests/test_tinydb.py` (4 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def upsert(self, document: Mapping, cond: Optional[QueryLike] = None) -> List[int]:
```

## Documented behaviour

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

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `Table.upsert`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
