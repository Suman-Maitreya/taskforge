# Implement `best_combination`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `best_combination` in `shop/discounts.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def best_combination(codes: list[DiscountCode], cart: Cart) -> tuple[list[DiscountCode], int]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Choose which codes to apply: all stackable codes together, or the single best
> non-stackable code, whichever saves more. Returns (codes, total discount); the
> total never exceeds the cart subtotal.

## Acceptance criteria

These 14 test(s) currently fail and must pass:

- `tests/test_discounts.py::test_best_combination_empty` (best combination empty)
- `tests/test_discounts.py::test_best_combination_never_exceeds_subtotal` (best combination never exceeds subtotal)
- `tests/test_discounts.py::test_best_combination_prefers_bigger_single` (best combination prefers bigger single)
- `tests/test_discounts.py::test_best_combination_prefers_stack` (best combination prefers stack)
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

All other 109 tests in the suite must keep passing. Only change `shop/discounts.py`.
