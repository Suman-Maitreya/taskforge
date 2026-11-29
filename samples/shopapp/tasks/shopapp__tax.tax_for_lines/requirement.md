# Implement `tax_for_lines`

**Codebase:** shopapp 1.0.0 · **File:** `shop/tax.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `tax_for_lines` in `shop/tax.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def tax_for_lines(region: str, lines: list[tuple[str, int]]) -> int:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Tax in cents on ``(category, amount)`` lines. Exempt categories are skipped;
> tax is computed on the taxable total, rounded once.

## Acceptance criteria

These 13 test(s) currently fail and must pass:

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
- `tests/test_tax.py::test_tax_for_lines_skips_exempt` (tax for lines skips exempt)
- `tests/test_tax.py::test_tax_no_lines` (tax no lines)
- `tests/test_tax.py::test_tax_rounds_once_on_total` (tax rounds once on total)

All other 110 tests in the suite must keep passing. Only change `shop/tax.py`.
