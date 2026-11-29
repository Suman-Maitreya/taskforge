# Implement `Checkout.__init__`

**Codebase:** shopapp 1.0.0 · **File:** `shop/orders.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Checkout.__init__` in `shop/orders.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __init__(self, inventory: Inventory, codebook: CodeBook, region: str, zone: str):
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 12 test(s) currently fail and must pass:

- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_place_out_of_stock_reserves_nothing` (place out of stock reserves nothing)
- `tests/test_orders.py::test_place_reserves_stock_and_numbers_orders` (place reserves stock and numbers orders)
- `tests/test_orders.py::test_price_does_not_touch_stock` (price does not touch stock)
- `tests/test_orders.py::test_price_empty_cart` (price empty cart)
- `tests/test_orders.py::test_price_express` (price express)
- `tests/test_orders.py::test_price_free_shipping_code` (price free shipping code)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_invalid_code` (price invalid code)
- `tests/test_orders.py::test_price_simple` (price simple)
- `tests/test_orders.py::test_price_stacks_stackable_codes` (price stacks stackable codes)
- `tests/test_orders.py::test_price_with_percent_code` (price with percent code)

All other 111 tests in the suite must keep passing. Only change `shop/orders.py`.
