# Write tests for `Table.contains`

**Codebase:** tinydb 4.8.2 · **File under test:** `tinydb/table.py` · **Type:** write tests

## Background

The tests that covered the method `Table.contains` have been deleted from `tests/test_storages.py`, `tests/test_tinydb.py` (8 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def contains(
        self,
        cond: Optional[QueryLike] = None,
        doc_id: Optional[int] = None
    ) -> bool:
```

## Documented behaviour

> Check whether the database contains a document matching a query or
> an ID.
>
> If ``doc_id`` is set, it checks if the db contains the specified ID.
>
> :param cond: the condition use
> :param doc_id: the document ID to look for

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `Table.contains`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
