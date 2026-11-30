# Write tests for `compose`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/functoolz.py` · **Type:** write tests

## Background

The tests that covered the function `compose` have been deleted from `toolz/tests/test_functoolz.py`, `toolz/tests/test_serialization.py` (7 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def compose(*funcs):
```

## Documented behaviour

> Compose functions to operate in series.
>
> Returns a function that applies other functions in sequence.
>
> Functions are applied from right to left so that
> ``compose(f, g, h)(x, y)`` is the same as ``f(g(h(x, y)))``.
>
> If no arguments are provided, the identity function (f(x) = x) is returned.
>
> >>> inc = lambda i: i + 1
> >>> compose(str, inc)(3)
> '4'
>
> See Also:
>     compose_left
>     pipe

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `compose`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
