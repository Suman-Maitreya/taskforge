# Write tests for `CachingMiddleware.write`

**Codebase:** tinydb 4.8.2 · **File under test:** `tinydb/middlewares.py` · **Type:** write tests

## Background

The tests that covered the method `CachingMiddleware.write` have been deleted from `tests/test_middlewares.py` (7 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def write(self, data):
        # Store data in cache
```

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 2 hidden faulty versions of `CachingMiddleware.write`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 2. Your score is the number caught with your tests added; the task is solved at 2 of 2.
- Only add or change test files. Do not change the code under test.
