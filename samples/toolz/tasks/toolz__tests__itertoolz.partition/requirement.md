# Write tests for `partition`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/itertoolz.py` · **Type:** write tests

## Background

The tests that covered the function `partition` have been deleted from `toolz/tests/test_itertoolz.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def partition(n, seq, pad=no_pad):
```

## Documented behaviour

> Partition sequence into tuples of length n
>
> >>> list(partition(2, [1, 2, 3, 4]))
> [(1, 2), (3, 4)]
>
> If the length of ``seq`` is not evenly divisible by ``n``, the final tuple
> is dropped if ``pad`` is not specified, or filled to length ``n`` by pad:
>
> >>> list(partition(2, [1, 2, 3, 4, 5]))
> [(1, 2), (3, 4)]
>
> >>> list(partition(2, [1, 2, 3, 4, 5], pad=None))
> [(1, 2), (3, 4), (5, None)]
>
> See Also:
>     partition_all

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 2 hidden faulty versions of `partition`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 2. Your score is the number caught with your tests added; the task is solved at 2 of 2.
- Only add or change test files. Do not change the code under test.
