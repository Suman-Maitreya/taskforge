# Implement `CodeBook.lookup`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `CodeBook.lookup` in `shop/discounts.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def lookup(self, text: str) -> DiscountCode:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Find a code, ignoring case and surrounding spaces.

## Acceptance criteria

These 12 test(s) currently fail and must pass:

- `tests/test_discounts.py::test_codebook_lookup_ignores_case_and_space` (codebook lookup ignores case and space)
- `tests/test_discounts.py::test_validate_category_must_be_in_cart` (validate category must be in cart)
- `tests/test_discounts.py::test_validate_expired` (validate expired)
- `tests/test_discounts.py::test_validate_min_subtotal` (validate min subtotal)
- `tests/test_discounts.py::test_validate_min_subtotal_exact` (validate min subtotal exact)
- `tests/test_discounts.py::test_validate_ok` (validate ok)
- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_price_free_shipping_code` (price free shipping code)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_invalid_code` (price invalid code)
- `tests/test_orders.py::test_price_stacks_stackable_codes` (price stacks stackable codes)
- `tests/test_orders.py::test_price_with_percent_code` (price with percent code)

All other 111 tests in the suite must keep passing. Only change `shop/discounts.py`.
