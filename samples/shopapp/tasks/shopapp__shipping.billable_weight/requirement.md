# Implement `billable_weight`

**Codebase:** shopapp 1.0.0 · **File:** `shop/shipping.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `billable_weight` in `shop/shipping.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def billable_weight(grams: int) -> int:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Weight rounded up to the next 100 g; anything under 100 g counts as 100 g.

## Acceptance criteria

These 15 test(s) currently fail and must pass:

- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_price_express` (price express)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_simple` (price simple)
- `tests/test_shipping.py::test_base_price_covers_first_kilo` (base price covers first kilo)
- `tests/test_shipping.py::test_billable_weight[0-100]` (billable weight)
- `tests/test_shipping.py::test_billable_weight[1-100]` (billable weight)
- `tests/test_shipping.py::test_billable_weight[100-100]` (billable weight)
- `tests/test_shipping.py::test_billable_weight[1000-1000]` (billable weight)
- `tests/test_shipping.py::test_billable_weight[101-200]` (billable weight)
- `tests/test_shipping.py::test_billable_weight[999-1000]` (billable weight)
- `tests/test_shipping.py::test_billable_weight_negative` (billable weight negative)
- `tests/test_shipping.py::test_express_doubles_and_is_never_free` (express doubles and is never free)
- `tests/test_shipping.py::test_free_shipping_threshold` (free shipping threshold)
- `tests/test_shipping.py::test_surcharge_per_started_500g` (surcharge per started 500g)

All other 108 tests in the suite must keep passing. Only change `shop/shipping.py`.
