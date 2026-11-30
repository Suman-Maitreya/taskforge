# Implement `partition`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `partition` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def partition(n, seq, pad=no_pad):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Partition sequence into tuples of length n
>
> >>> list(partition(2, [1, 2, 3, 4]))
> [(1, 2), (3, 4)]
>
> If the length of ``seq`` is not evenly divisible by ``n``, the final tuple
> is dropped if ``pad`` is not specified, or filled to length ``n`` by pad:
>
> >>> list(partition(2, [1, 2, 3, 4, 5]))
> [(1, 2), (3, 4)]
>
> >>> list(partition(2, [1, 2, 3, 4, 5], pad=None))
> [(1, 2), (3, 4), (5, None)]
>
> See Also:
>     partition_all

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_partition` (partition)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
