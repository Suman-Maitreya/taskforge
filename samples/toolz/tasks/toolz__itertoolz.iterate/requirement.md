# Implement `iterate`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `iterate` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def iterate(func, x):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Repeatedly apply a function func onto an original input
>
> Yields x, then func(x), then func(func(x)), then func(func(func(x))), etc..
>
> >>> def inc(x):  return x + 1
> >>> counter = iterate(inc, 0)
> >>> next(counter)
> 0
> >>> next(counter)
> 1
> >>> next(counter)
> 2
>
> >>> double = lambda x: x * 2
> >>> powers_of_two = iterate(double, 1)
> >>> next(powers_of_two)
> 1
> >>> next(powers_of_two)
> 2
> >>> next(powers_of_two)
> 4
> >>> next(powers_of_two)
> 8

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_iterate` (iterate)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
