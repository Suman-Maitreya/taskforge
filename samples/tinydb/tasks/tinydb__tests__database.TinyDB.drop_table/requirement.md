# Write tests for `TinyDB.drop_table`

**Codebase:** tinydb 4.8.2 · **File under test:** `tinydb/database.py` · **Type:** write tests

## Background

The tests that covered the method `TinyDB.drop_table` have been deleted from `tests/test_tinydb.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def drop_table(self, name: str) -> None:
```

## Documented behaviour

> Drop a specific table from the database. **CANNOT BE REVERSED!**
>
> :param name: The name of the table to drop.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `TinyDB.drop_table`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
