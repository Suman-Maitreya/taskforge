# Write tests for `isdistinct`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/itertoolz.py` · **Type:** write tests

## Background

The tests that covered the function `isdistinct` have been deleted from `toolz/tests/test_itertoolz.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def isdistinct(seq):
```

## Documented behaviour

> All values in sequence are distinct
>
> >>> isdistinct([1, 2, 3])
> True
> >>> isdistinct([1, 2, 1])
> False
>
> >>> isdistinct("Hello")
> False
> >>> isdistinct("World")
> True

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `isdistinct`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
