# Write tests for `thread_first`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/functoolz.py` · **Type:** write tests

## Background

The tests that covered the function `thread_first` have been deleted from `toolz/tests/test_functoolz.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def thread_first(val, *forms):
```

## Documented behaviour

> Thread value through a sequence of functions/forms
>
> >>> def double(x): return 2*x
> >>> def inc(x):    return x + 1
> >>> thread_first(1, inc, double)
> 4
>
> If the function expects more than one input you can specify those inputs
> in a tuple.  The value is used as the first input.
>
> >>> def add(x, y): return x + y
> >>> def pow(x, y): return x**y
> >>> thread_first(1, (add, 4), (pow, 2))  # pow(add(1, 4), 2)
> 25
>
> So in general
>     thread_first(x, f, (g, y, z))
> expands to
>     g(f(x), y, z)
>
> See Also:
>     thread_last

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `thread_first`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
