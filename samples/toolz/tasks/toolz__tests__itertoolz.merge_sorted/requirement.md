# Write tests for `merge_sorted`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/itertoolz.py` · **Type:** write tests

## Background

The tests that covered the function `merge_sorted` have been deleted from `toolz/tests/test_itertoolz.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def merge_sorted(*seqs, **kwargs):
```

## Documented behaviour

> Merge and sort a collection of sorted collections
>
> This works lazily and only keeps one value from each iterable in memory.
>
> >>> list(merge_sorted([1, 3, 5], [2, 4, 6]))
> [1, 2, 3, 4, 5, 6]
>
> >>> ''.join(merge_sorted('abc', 'abc', 'abc'))
> 'aaabbbccc'
>
> The "key" function used to sort the input may be passed as a keyword.
>
> >>> list(merge_sorted([2, 3], [1, 3], key=lambda x: x // 3))
> [2, 1, 3, 3]

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `merge_sorted`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
