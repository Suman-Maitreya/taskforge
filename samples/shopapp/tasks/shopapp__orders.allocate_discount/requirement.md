# Implement `allocate_discount`

**Codebase:** shopapp 1.0.0 · **File:** `shop/orders.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `allocate_discount` in `shop/orders.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def allocate_discount(discount: int, lines: list[tuple[str, int]]) -> list[int]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Spread ``discount`` over ``(category, amount)`` lines in proportion to their
> amounts, in whole cents, summing exactly to ``discount``. Leftover cents go to
> the largest lines first.

## Acceptance criteria

These 13 test(s) currently fail and must pass:

- `tests/test_orders.py::test_allocate_discount_leftover_to_largest` (allocate discount leftover to largest)
- `tests/test_orders.py::test_allocate_discount_proportional` (allocate discount proportional)
- `tests/test_orders.py::test_allocate_discount_zero_total` (allocate discount zero total)
- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_place_out_of_stock_reserves_nothing` (place out of stock reserves nothing)
- `tests/test_orders.py::test_place_reserves_stock_and_numbers_orders` (place reserves stock and numbers orders)
- `tests/test_orders.py::test_price_does_not_touch_stock` (price does not touch stock)
- `tests/test_orders.py::test_price_express` (price express)
- `tests/test_orders.py::test_price_free_shipping_code` (price free shipping code)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_simple` (price simple)
- `tests/test_orders.py::test_price_stacks_stackable_codes` (price stacks stackable codes)
- `tests/test_orders.py::test_price_with_percent_code` (price with percent code)

All other 110 tests in the suite must keep passing. Only change `shop/orders.py`.
