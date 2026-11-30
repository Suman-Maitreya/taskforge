# Implement `pipe`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `pipe` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def pipe(data, *funcs):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Pipe a value through a sequence of functions
>
> I.e. ``pipe(data, f, g, h)`` is equivalent to ``h(g(f(data)))``
>
> We think of the value as progressing through a pipe of several
> transformations, much like pipes in UNIX
>
> ``$ cat data | f | g | h``
>
> >>> double = lambda i: 2 * i
> >>> pipe(3, double, str)
> '6'
>
> See Also:
>     compose
>     compose_left
>     thread_first
>     thread_last

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_pipe` (pipe)

All other 186 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
