# Write tests for `topk`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/itertoolz.py` · **Type:** write tests

## Background

The tests that covered the function `topk` have been deleted from `toolz/tests/test_itertoolz.py` (2 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def topk(k, seq, key=None):
```

## Documented behaviour

> Find the k largest elements of a sequence
>
> Operates lazily in ``n*log(k)`` time
>
> >>> topk(2, [1, 100, 10, 1000])
> (1000, 100)
>
> Use a key function to change sorted order
>
> >>> topk(2, ['Alice', 'Bob', 'Charlie', 'Dan'], key=len)
> ('Charlie', 'Alice')
>
> See also:
>     heapq.nlargest

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `topk`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
