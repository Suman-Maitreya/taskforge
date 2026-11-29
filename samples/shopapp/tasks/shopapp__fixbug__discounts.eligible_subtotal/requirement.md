# Fix a bug in `eligible_subtotal`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `eligible_subtotal` in `shop/discounts.py` no longer behaves as documented. 3 test(s) that exercise it now fail. The regression is a small change somewhere inside `eligible_subtotal`; the rest of the codebase is correct.

## Failing tests

- `tests/test_discounts.py::test_eligible_subtotal` (eligible subtotal)
- `tests/test_discounts.py::test_percent_discount_category_only` (percent discount category only)
- `tests/test_discounts.py::test_validate_category_must_be_in_cart` (validate category must be in cart)

## Acceptance criteria

- All the failing tests above pass.
- All other 120 tests in the suite keep passing.
- Only `shop/discounts.py` is changed; the tests are not edited.
