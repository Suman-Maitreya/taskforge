# Implement `thread_last`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `thread_last` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def thread_last(val, *forms):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Thread value through a sequence of functions/forms
>
> >>> def double(x): return 2*x
> >>> def inc(x):    return x + 1
> >>> thread_last(1, inc, double)
> 4
>
> If the function expects more than one input you can specify those inputs
> in a tuple.  The value is used as the last input.
>
> >>> def add(x, y): return x + y
> >>> def pow(x, y): return x**y
> >>> thread_last(1, (add, 4), (pow, 2))  # pow(2, add(4, 1))
> 32
>
> So in general
>     thread_last(x, f, (g, y, z))
> expands to
>     g(y, z, f(x))
>
> >>> def iseven(x):
> ...     return x % 2 == 0
> >>> list(thread_last([1, 2, 3], (map, inc), (filter, iseven)))
> [2, 4]
>
> See Also:
>     thread_first

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_thread_last` (thread last)

All other 186 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
