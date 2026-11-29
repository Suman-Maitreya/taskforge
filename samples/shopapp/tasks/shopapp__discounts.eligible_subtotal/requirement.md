# Implement `eligible_subtotal`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `eligible_subtotal` in `shop/discounts.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def eligible_subtotal(code: DiscountCode, cart: Cart) -> int:
```

## Expected behaviour

The docstring in the stub describes the contract:

> The part of the cart the code applies to: everything, or one category.

## Acceptance criteria

These 16 test(s) currently fail and must pass:

- `tests/test_discounts.py::test_best_combination_never_exceeds_subtotal` (best combination never exceeds subtotal)
- `tests/test_discounts.py::test_best_combination_prefers_bigger_single` (best combination prefers bigger single)
- `tests/test_discounts.py::test_best_combination_prefers_stack` (best combination prefers stack)
- `tests/test_discounts.py::test_bogo_category` (bogo category)
- `tests/test_discounts.py::test_eligible_subtotal` (eligible subtotal)
- `tests/test_discounts.py::test_fixed_discount_capped_at_subtotal` (fixed discount capped at subtotal)
- `tests/test_discounts.py::test_free_shipping_code_takes_nothing` (free shipping code takes nothing)
- `tests/test_discounts.py::test_percent_discount` (percent discount)
- `tests/test_discounts.py::test_percent_discount_category_only` (percent discount category only)
- `tests/test_discounts.py::test_unknown_kind` (unknown kind)
- `tests/test_discounts.py::test_validate_category_must_be_in_cart` (validate category must be in cart)
- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_price_free_shipping_code` (price free shipping code)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_stacks_stackable_codes` (price stacks stackable codes)
- `tests/test_orders.py::test_price_with_percent_code` (price with percent code)

All other 107 tests in the suite must keep passing. Only change `shop/discounts.py`.
