# Implement `Cart.add`

**Codebase:** shopapp 1.0.0 · **File:** `shop/cart.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Cart.add` in `shop/cart.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def add(self, sku: str, qty: int = 1) -> Line:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Add ``qty`` of a product, merging with an existing line. A line may hold
> at most ``MAX_QTY_PER_LINE`` units.

## Acceptance criteria

These 42 test(s) currently fail and must pass:

- `tests/test_cart.py::test_add_max_per_line` (add max per line)
- `tests/test_cart.py::test_add_merges_lines` (add merges lines)
- `tests/test_cart.py::test_add_new_line` (add new line)
- `tests/test_cart.py::test_add_rejects_bad_qty[-2]` (add rejects bad qty)
- `tests/test_cart.py::test_add_rejects_bad_qty[0]` (add rejects bad qty)
- `tests/test_cart.py::test_add_unknown_sku` (add unknown sku)
- `tests/test_cart.py::test_lines_keep_insertion_order` (lines keep insertion order)
- `tests/test_cart.py::test_remove` (remove)
- `tests/test_cart.py::test_set_qty` (set qty)
- `tests/test_cart.py::test_set_qty_errors` (set qty errors)
- `tests/test_cart.py::test_totals` (totals)
- `tests/test_discounts.py::test_best_combination_empty` (best combination empty)
- `tests/test_discounts.py::test_best_combination_never_exceeds_subtotal` (best combination never exceeds subtotal)
- `tests/test_discounts.py::test_best_combination_prefers_bigger_single` (best combination prefers bigger single)
- `tests/test_discounts.py::test_best_combination_prefers_stack` (best combination prefers stack)
- `tests/test_discounts.py::test_bogo_buy_two_get_one` (bogo buy two get one)
- `tests/test_discounts.py::test_bogo_category` (bogo category)
- `tests/test_discounts.py::test_bogo_cheapest_free_in_each_group` (bogo cheapest free in each group)
- `tests/test_discounts.py::test_bogo_incomplete_group_gets_nothing` (bogo incomplete group gets nothing)
- `tests/test_discounts.py::test_bogo_rejects_bad_config` (bogo rejects bad config)
- `tests/test_discounts.py::test_eligible_subtotal` (eligible subtotal)
- `tests/test_discounts.py::test_fixed_discount_capped_at_subtotal` (fixed discount capped at subtotal)
- `tests/test_discounts.py::test_free_shipping_code_takes_nothing` (free shipping code takes nothing)
- `tests/test_discounts.py::test_percent_discount` (percent discount)
- `tests/test_discounts.py::test_percent_discount_category_only` (percent discount category only)
- `tests/test_discounts.py::test_unknown_kind` (unknown kind)
- `tests/test_discounts.py::test_validate_category_must_be_in_cart` (validate category must be in cart)
- `tests/test_discounts.py::test_validate_expired` (validate expired)
- `tests/test_discounts.py::test_validate_min_subtotal` (validate min subtotal)
- `tests/test_discounts.py::test_validate_min_subtotal_exact` (validate min subtotal exact)
- `tests/test_discounts.py::test_validate_ok` (validate ok)
- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_place_out_of_stock_reserves_nothing` (place out of stock reserves nothing)
- `tests/test_orders.py::test_place_reserves_stock_and_numbers_orders` (place reserves stock and numbers orders)
- `tests/test_orders.py::test_price_does_not_touch_stock` (price does not touch stock)
- `tests/test_orders.py::test_price_express` (price express)
- `tests/test_orders.py::test_price_free_shipping_code` (price free shipping code)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_invalid_code` (price invalid code)
- `tests/test_orders.py::test_price_simple` (price simple)
- `tests/test_orders.py::test_price_stacks_stackable_codes` (price stacks stackable codes)
- `tests/test_orders.py::test_price_with_percent_code` (price with percent code)

All other 81 tests in the suite must keep passing. Only change `shop/cart.py`.
