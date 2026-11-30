# Implement `thread_first`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `thread_first` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def thread_first(val, *forms):
```

## Expected behaviour

The docstring in the stub describes the contract:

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

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_thread_first` (thread first)

All other 186 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
