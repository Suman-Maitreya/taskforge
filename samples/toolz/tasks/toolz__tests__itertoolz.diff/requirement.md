# Write tests for `diff`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/itertoolz.py` · **Type:** write tests

## Background

The tests that covered the function `diff` have been deleted from `toolz/tests/test_itertoolz.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def diff(*seqs, **kwargs):
```

## Documented behaviour

> Return those items that differ between sequences
>
> >>> list(diff([1, 2, 3], [1, 2, 10, 100]))
> [(3, 10)]
>
> Shorter sequences may be padded with a ``default`` value:
>
> >>> list(diff([1, 2, 3], [1, 2, 10, 100], default=None))
> [(3, 10), (None, 100)]
>
> A ``key`` function may also be applied to each item to use during
> comparisons:
>
> >>> list(diff(['apples', 'bananas'], ['Apples', 'Oranges'], key=str.lower))
> [('bananas', 'Oranges')]

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `diff`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
