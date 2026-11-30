# Implement `_merge_sorted_binary_key`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The function `_merge_sorted_binary_key` in `toolz/itertoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def _merge_sorted_binary_key(seqs, key):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this function and from the acceptance tests below.

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `toolz/tests/test_itertoolz.py::test_merge_sorted` (merge sorted)

All other 186 tests in the suite must keep passing. Only change `toolz/itertoolz.py`.
