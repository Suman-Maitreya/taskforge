# Write tests for `unique`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/itertoolz.py` · **Type:** write tests

## Background

The tests that covered the function `unique` have been deleted from `toolz/tests/test_itertoolz.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def unique(seq, key=None):
```

## Documented behaviour

> Return only unique elements of a sequence
>
> >>> tuple(unique((1, 2, 3)))
> (1, 2, 3)
> >>> tuple(unique((1, 2, 1, 3)))
> (1, 2, 3)
>
> Uniqueness can be defined by key keyword
>
> >>> tuple(unique(['cat', 'mouse', 'dog', 'hen'], key=len))
> ('cat', 'mouse')

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `unique`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
