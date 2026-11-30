# Implement `interpose`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `interpose` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def interpose(el, seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Introduce element between each pair of elements in seq
>
> >>> list(interpose("a", [1, 2, 3]))
> [1, 'a', 2, 'a', 3]
> >>> list(interpose("a", []))
> []

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_interpose` (interpose)
- `toolz/tests/test_itertoolz.py::test_interpose_empty` (interpose empty)

All other 185 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
