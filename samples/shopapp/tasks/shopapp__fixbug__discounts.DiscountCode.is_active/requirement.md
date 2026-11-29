# Fix a bug in `DiscountCode.is_active`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `DiscountCode.is_active` in `shop/discounts.py` no longer behaves as documented. 13 test(s) that exercise it now fail. The regression is a small change somewhere inside `DiscountCode.is_active`; the rest of the codebase is correct.

## Failing tests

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

## Acceptance criteria

- All the failing tests above pass.
- All other 110 tests in the suite keep passing.
- Only `shop/discounts.py` is changed; the tests are not edited.
