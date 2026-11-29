# Fix a bug in `Checkout.place`

**Codebase:** shopapp 1.0.0 · **File:** `shop/orders.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `Checkout.place` in `shop/orders.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `Checkout.place`; the rest of the codebase is correct.

## Failing tests

- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)

## Acceptance criteria

- All the failing tests above pass.
- All other 122 tests in the suite keep passing.
- Only `shop/orders.py` is changed; the tests are not edited.
