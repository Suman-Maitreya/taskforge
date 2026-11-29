# Write tests for `Query.search`

**Codebase:** tinydb 4.8.2 · **File under test:** `tinydb/queries.py` · **Type:** write tests

## Background

The tests that covered the method `Query.search` have been deleted from `tests/test_queries.py` (2 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def search(self, regex: str, flags: int = 0) -> QueryInstance:
```

## Documented behaviour

> Run a regex test against a dict value (only substring string has to
> match).
>
> >>> Query().f1.search(r'^\w+$')
>
> :param regex: The regular expression to use for matching
> :param flags: regex flags to pass to ``re.match``

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `Query.search`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
