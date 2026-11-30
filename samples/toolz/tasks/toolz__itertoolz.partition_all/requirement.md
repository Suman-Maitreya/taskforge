# Implement `partition_all`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The function `partition_all` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def partition_all(n, seq):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Partition all elements of sequence into tuples of length at most n
>
> The final tuple may be shorter to accommodate extra elements.
>
> >>> list(partition_all(2, [1, 2, 3, 4]))
> [(1, 2), (3, 4)]
>
> >>> list(partition_all(2, [1, 2, 3, 4, 5]))
> [(1, 2), (3, 4), (5,)]
>
> See Also:
>     partition

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_partition_all` (partition all)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
