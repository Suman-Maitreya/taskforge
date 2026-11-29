# Implement `shipping_cost`

**Codebase:** shopapp 1.0.0 · **File:** `shop/shipping.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The function `shipping_cost` in `shop/shipping.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def shipping_cost(grams: int, zone: str, subtotal: int, express: bool = False) -> int:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Shipping in cents. Base price per zone covers the first kilo; each started
> 500 g beyond that adds a surcharge. Local and domestic orders with a subtotal of
> at least ``FREE_SHIPPING_OVER`` ship free unless express. Express doubles the price.

## Acceptance criteria

These 13 test(s) currently fail and must pass:

- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_place_out_of_stock_reserves_nothing` (place out of stock reserves nothing)
- `tests/test_orders.py::test_place_reserves_stock_and_numbers_orders` (place reserves stock and numbers orders)
- `tests/test_orders.py::test_price_does_not_touch_stock` (price does not touch stock)
- `tests/test_orders.py::test_price_express` (price express)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_simple` (price simple)
- `tests/test_orders.py::test_price_with_percent_code` (price with percent code)
- `tests/test_shipping.py::test_base_price_covers_first_kilo` (base price covers first kilo)
- `tests/test_shipping.py::test_express_doubles_and_is_never_free` (express doubles and is never free)
- `tests/test_shipping.py::test_free_shipping_threshold` (free shipping threshold)
- `tests/test_shipping.py::test_surcharge_per_started_500g` (surcharge per started 500g)
- `tests/test_shipping.py::test_unknown_zone` (unknown zone)

All other 110 tests in the suite must keep passing. Only change `shop/shipping.py`.
