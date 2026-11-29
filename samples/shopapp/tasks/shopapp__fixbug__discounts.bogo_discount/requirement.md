# Fix a bug in `bogo_discount`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the function `bogo_discount` in `shop/discounts.py` no longer behaves as documented. 3 test(s) that exercise it now fail. The regression is a small change somewhere inside `bogo_discount`; the rest of the codebase is correct.

## Failing tests

- `tests/test_discounts.py::test_bogo_buy_two_get_one` (bogo buy two get one)
- `tests/test_discounts.py::test_bogo_category` (bogo category)
- `tests/test_discounts.py::test_bogo_cheapest_free_in_each_group` (bogo cheapest free in each group)

## Acceptance criteria

- All the failing tests above pass.
- All other 120 tests in the suite keep passing.
- Only `shop/discounts.py` is changed; the tests are not edited.
