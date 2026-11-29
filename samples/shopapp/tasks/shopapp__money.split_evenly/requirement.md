# Implement `split_evenly`

**Codebase:** shopapp 1.0.0 · **File:** `shop/money.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `split_evenly` in `shop/money.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def split_evenly(cents: int, parts: int) -> list[int]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Split ``cents`` into ``parts`` amounts that differ by at most one cent and sum
> exactly to ``cents``. Earlier parts get the extra cents.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_money.py::test_split_evenly` (split evenly)
- `tests/test_money.py::test_split_evenly_rejects_zero_parts` (split evenly rejects zero parts)

All other 121 tests in the suite must keep passing. Only change `shop/money.py`.
