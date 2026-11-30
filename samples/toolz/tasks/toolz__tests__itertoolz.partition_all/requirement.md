# Write tests for `partition_all`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/itertoolz.py` · **Type:** write tests

## Background

The tests that covered the function `partition_all` have been deleted from `toolz/tests/test_itertoolz.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def partition_all(n, seq):
```

## Documented behaviour

> Partition all elements of sequence into tuples of length at most n
>
> The final tuple may be shorter to accommodate extra elements.
>
> >>> list(partition_all(2, [1, 2, 3, 4]))
> [(1, 2), (3, 4)]
>
> >>> list(partition_all(2, [1, 2, 3, 4, 5]))
> [(1, 2), (3, 4), (5,)]
>
> See Also:
>     partition

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `partition_all`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
