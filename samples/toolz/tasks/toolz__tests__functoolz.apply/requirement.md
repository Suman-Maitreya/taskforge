# Write tests for `apply`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/functoolz.py` · **Type:** write tests

## Background

The tests that covered the function `apply` have been deleted from `toolz/tests/test_functoolz.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def apply(*func_and_args, **kwargs):
```

## Documented behaviour

> Applies a function and returns the results
>
> >>> def double(x): return 2*x
> >>> def inc(x):    return x + 1
> >>> apply(double, 5)
> 10
>
> >>> tuple(map(apply, [double, inc, double], [10, 500, 8000]))
> (20, 501, 16000)

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `apply`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
