# Fix a bug in `discount_amount`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the function `discount_amount` in `shop/discounts.py` no longer behaves as documented. 9 test(s) that exercise it now fail. The regression is a small change somewhere inside `discount_amount`; the rest of the codebase is correct.

## Failing tests

- `tests/test_discounts.py::test_best_combination_never_exceeds_subtotal` (best combination never exceeds subtotal)
- `tests/test_discounts.py::test_best_combination_prefers_bigger_single` (best combination prefers bigger single)
- `tests/test_discounts.py::test_best_combination_prefers_stack` (best combination prefers stack)
- `tests/test_discounts.py::test_bogo_category` (bogo category)
- `tests/test_discounts.py::test_fixed_discount_capped_at_subtotal` (fixed discount capped at subtotal)
- `tests/test_discounts.py::test_unknown_kind` (unknown kind)
- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)
- `tests/test_orders.py::test_price_stacks_stackable_codes` (price stacks stackable codes)

## Acceptance criteria

- All the failing tests above pass.
- All other 114 tests in the suite keep passing.
- Only `shop/discounts.py` is changed; the tests are not edited.
