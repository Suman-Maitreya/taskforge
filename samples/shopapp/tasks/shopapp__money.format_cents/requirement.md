# Implement `format_cents`

**Codebase:** shopapp 1.0.0 · **File:** `shop/money.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `format_cents` in `shop/money.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def format_cents(cents: int) -> str:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Render cents as ``"$1,299.99"``; negative amounts as ``"-$5.00"``.

## Acceptance criteria

These 6 test(s) currently fail and must pass:

- `tests/test_money.py::test_format_cents[-500--$5.00]` (format cents)
- `tests/test_money.py::test_format_cents[0-$0.00]` (format cents)
- `tests/test_money.py::test_format_cents[100000000-$1,000,000.00]` (format cents)
- `tests/test_money.py::test_format_cents[1250-$12.50]` (format cents)
- `tests/test_money.py::test_format_cents[129999-$1,299.99]` (format cents)
- `tests/test_money.py::test_format_cents[5-$0.05]` (format cents)

All other 117 tests in the suite must keep passing. Only change `shop/money.py`.
