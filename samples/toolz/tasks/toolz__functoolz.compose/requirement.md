# Implement `compose`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `compose` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def compose(*funcs):
```

## Expected behaviour

The docstring in the stub describes the contract:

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

## Acceptance criteria

These 7 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_complement` (complement)
- `toolz/tests/test_functoolz.py::test_compose` (compose)
- `toolz/tests/test_functoolz.py::test_compose_annotations` (compose annotations)
- `toolz/tests/test_functoolz.py::test_compose_left` (compose left)
- `toolz/tests/test_functoolz.py::test_compose_metadata` (compose metadata)
- `toolz/tests/test_serialization.py::test_complement` (complement)
- `toolz/tests/test_serialization.py::test_compose` (compose)

All other 180 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
