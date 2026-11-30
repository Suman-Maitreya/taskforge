# Implement `apply`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `apply` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def apply(*func_and_args, **kwargs):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Applies a function and returns the results
>
> >>> def double(x): return 2*x
> >>> def inc(x):    return x + 1
> >>> apply(double, 5)
> 10
>
> >>> tuple(map(apply, [double, inc, double], [10, 500, 8000]))
> (20, 501, 16000)

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_apply` (apply)

All other 186 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
