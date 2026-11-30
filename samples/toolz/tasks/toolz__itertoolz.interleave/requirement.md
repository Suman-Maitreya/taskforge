# Implement `interleave`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `interleave` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def interleave(seqs):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Interleave a sequence of sequences
>
> >>> list(interleave([[1, 2], [3, 4]]))
> [1, 3, 2, 4]
>
> >>> ''.join(interleave(('ABC', 'XY')))
> 'AXBYC'
>
> Both the individual sequences and the sequence of sequences may be infinite
>
> Returns a lazy iterator

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_interleave` (interleave)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
