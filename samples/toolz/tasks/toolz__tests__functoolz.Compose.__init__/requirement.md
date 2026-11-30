# Write tests for `Compose.__init__`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/functoolz.py` · **Type:** write tests

## Background

The tests that covered the method `Compose.__init__` have been deleted from `toolz/tests/test_functoolz.py`, `toolz/tests/test_serialization.py` (7 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def __init__(self, funcs):
```

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 2 hidden faulty versions of `Compose.__init__`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 2. Your score is the number caught with your tests added; the task is solved at 2 of 2.
- Only add or change test files. Do not change the code under test.
