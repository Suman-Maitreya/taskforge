# Write tests for `Query.all`

**Codebase:** tinydb 4.8.2 · **File under test:** `tinydb/queries.py` · **Type:** write tests

## Background

The tests that covered the method `Query.all` have been deleted from `tests/test_queries.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def all(self, cond: Union['QueryInstance', List[Any]]) -> QueryInstance:
```

## Documented behaviour

> Check if a condition is met by all documents in a list,
> where a condition can also be a sequence (e.g. list).
>
> >>> Query().f1.all(Query().f2 == 1)
>
> Matches::
>
>     {'f1': [{'f2': 1}, {'f2': 1}]}
>
> >>> Query().f1.all([1, 2, 3])
>
> Matches::
>
>     {'f1': [1, 2, 3, 4, 5]}
>
> :param cond: Either a query that all documents have to match or a list
>              which has to be contained in the tested document.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `Query.all`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
