# Implement `to_cents`

**Codebase:** shopapp 1.0.0 · **File:** `shop/money.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `to_cents` in `shop/money.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def to_cents(amount: str | int | float) -> int:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Parse ``"12.50"``, ``12.5`` or ``12`` into cents (1250).
>
> Strings may carry a leading currency symbol and thousands separators,
> e.g. ``"$1,299.99"``. More than two decimal places is an error.

## Acceptance criteria

These 13 test(s) currently fail and must pass:

- `tests/test_money.py::test_to_cents_numbers` (to cents numbers)
- `tests/test_money.py::test_to_cents_rejects[$]` (to cents rejects)
- `tests/test_money.py::test_to_cents_rejects[1.2.3]` (to cents rejects)
- `tests/test_money.py::test_to_cents_rejects[1.234]` (to cents rejects)
- `tests/test_money.py::test_to_cents_rejects[]` (to cents rejects)
- `tests/test_money.py::test_to_cents_rejects[abc]` (to cents rejects)
- `tests/test_money.py::test_to_cents_strings[ 3.10 -310]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[$1,299.99-129999]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[-5.25--525]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[0.07-7]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[12-1200]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[12.5-1250]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[12.50-1250]` (to cents strings)

All other 110 tests in the suite must keep passing. Only change `shop/money.py`.
