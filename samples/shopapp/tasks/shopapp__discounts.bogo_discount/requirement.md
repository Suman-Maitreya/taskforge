# Implement `bogo_discount`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `bogo_discount` in `shop/discounts.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def bogo_discount(code: DiscountCode, cart: Cart) -> int:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Buy ``code.buy`` get ``code.get`` free among eligible units: every group of
> ``buy + get`` units makes its ``get`` cheapest units free.

## Acceptance criteria

These 5 test(s) currently fail and must pass:

- `tests/test_discounts.py::test_bogo_buy_two_get_one` (bogo buy two get one)
- `tests/test_discounts.py::test_bogo_category` (bogo category)
- `tests/test_discounts.py::test_bogo_cheapest_free_in_each_group` (bogo cheapest free in each group)
- `tests/test_discounts.py::test_bogo_incomplete_group_gets_nothing` (bogo incomplete group gets nothing)
- `tests/test_discounts.py::test_bogo_rejects_bad_config` (bogo rejects bad config)

All other 118 tests in the suite must keep passing. Only change `shop/discounts.py`.
