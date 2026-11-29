# Fix a bug in `tax_for_lines`

**Codebase:** shopapp 1.0.0 · **File:** `shop/tax.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `tax_for_lines` in `shop/tax.py` no longer behaves as documented. 4 test(s) that exercise it now fail. The regression is a small change somewhere inside `tax_for_lines`; the rest of the codebase is correct.

## Failing tests

- `tests/test_orders.py::test_price_simple` (price simple)
- `tests/test_orders.py::test_price_with_percent_code` (price with percent code)
- `tests/test_tax.py::test_tax_for_lines_skips_exempt` (tax for lines skips exempt)
- `tests/test_tax.py::test_tax_rounds_once_on_total` (tax rounds once on total)

## Acceptance criteria

- All the failing tests above pass.
- All other 119 tests in the suite keep passing.
- Only `shop/tax.py` is changed; the tests are not edited.
