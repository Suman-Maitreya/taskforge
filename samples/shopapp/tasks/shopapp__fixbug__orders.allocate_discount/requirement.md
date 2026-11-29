# Fix a bug in `allocate_discount`

**Codebase:** shopapp 1.0.0 · **File:** `shop/orders.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the function `allocate_discount` in `shop/orders.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `allocate_discount`; the rest of the codebase is correct.

## Failing tests

- `tests/test_orders.py::test_allocate_discount_leftover_to_largest` (allocate discount leftover to largest)
- `tests/test_orders.py::test_allocate_discount_proportional` (allocate discount proportional)

## Acceptance criteria

- All the failing tests above pass.
- All other 121 tests in the suite keep passing.
- Only `shop/orders.py` is changed; the tests are not edited.
