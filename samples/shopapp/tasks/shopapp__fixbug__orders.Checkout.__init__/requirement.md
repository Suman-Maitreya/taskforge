# Fix a bug in `Checkout.__init__`

**Codebase:** shopapp 1.0.0 · **File:** `shop/orders.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Checkout.__init__` in `shop/orders.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `Checkout.__init__`; the rest of the codebase is correct.

## Failing tests

- `tests/test_orders.py::test_place_reserves_stock_and_numbers_orders` (place reserves stock and numbers orders)

## Acceptance criteria

- All the failing tests above pass.
- All other 122 tests in the suite keep passing.
- Only `shop/orders.py` is changed; the tests are not edited.
