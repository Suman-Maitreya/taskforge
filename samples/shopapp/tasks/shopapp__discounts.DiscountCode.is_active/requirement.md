# Implement `DiscountCode.is_active`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `DiscountCode.is_active` in `shop/discounts.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def is_active(self, today: date) -> bool:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Inside its date window (both ends inclusive) and not used up.

## Acceptance criteria

These 13 test(s) currently fail and must pass:

- `tests/test_discounts.py::test_is_active_max_uses` (is active max uses)
- `tests/test_discounts.py::test_is_active_no_limits` (is active no limits)
- `tests/test_discounts.py::test_is_active_window_inclusive` (is active window inclusive)
- `tests/test_discounts.py::test_validate_category_must_be_in_cart` (validate category must be in cart)
- `tests/test_discounts.py::test_validate_expired` (validate expired)
- `tests/test_discounts.py::test_validate_min_subtotal` (validate min subtotal)
- `tests/test_discounts.py::test_validate_min_subtotal_exact` (validate min subtotal exact)
- `tests/test_discounts.py::test_validate_ok` (validate ok)
- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_price_free_shipping_code` (price free shipping code)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_stacks_stackable_codes` (price stacks stackable codes)
- `tests/test_orders.py::test_price_with_percent_code` (price with percent code)

All other 110 tests in the suite must keep passing. Only change `shop/discounts.py`.
