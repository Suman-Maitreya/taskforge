# Fix a bug in `Checkout.price`

**Codebase:** shopapp 1.0.0 · **File:** `shop/orders.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `Checkout.price` in `shop/orders.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `Checkout.price`; the rest of the codebase is correct.

## Failing tests

- `tests/test_orders.py::test_price_free_shipping_code` (price free shipping code)
- `tests/test_orders.py::test_price_free_shipping_uses_discounted_subtotal` (price free shipping uses discounted subtotal)

## Acceptance criteria

- All the failing tests above pass.
- All other 121 tests in the suite keep passing.
- Only `shop/orders.py` is changed; the tests are not edited.
