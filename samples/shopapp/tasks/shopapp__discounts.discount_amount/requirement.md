# Implement `discount_amount`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `discount_amount` in `shop/discounts.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def discount_amount(code: DiscountCode, cart: Cart) -> int:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Cents taken off the cart's subtotal by this code (never more than the
> eligible subtotal). Free shipping codes take nothing off the subtotal.

## Acceptance criteria

These 14 test(s) currently fail and must pass:

- `tests/test_discounts.py::test_best_combination_never_exceeds_subtotal` (best combination never exceeds subtotal)
- `tests/test_discounts.py::test_best_combination_prefers_bigger_single` (best combination prefers bigger single)
- `tests/test_discounts.py::test_best_combination_prefers_stack` (best combination prefers stack)
- `tests/test_discounts.py::test_bogo_category` (bogo category)
- `tests/test_discounts.py::test_fixed_discount_capped_at_subtotal` (fixed discount capped at subtotal)
- `tests/test_discounts.py::test_free_shipping_code_takes_nothing` (free shipping code takes nothing)
- `tests/test_discounts.py::test_percent_discount` (percent discount)
- `tests/test_discounts.py::test_percent_discount_category_only` (percent discount category only)
- `tests/test_discounts.py::test_unknown_kind` (unknown kind)
- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_price_free_shipping_code` (price free shipping code)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_stacks_stackable_codes` (price stacks stackable codes)
- `tests/test_orders.py::test_price_with_percent_code` (price with percent code)

All other 109 tests in the suite must keep passing. Only change `shop/discounts.py`.
