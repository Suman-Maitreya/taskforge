# Fix a bug in `Cart.set_qty`

**Codebase:** shopapp 1.0.0 · **File:** `shop/cart.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `Cart.set_qty` in `shop/cart.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `Cart.set_qty`; the rest of the codebase is correct.

## Failing tests

- `tests/test_cart.py::test_set_qty` (set qty)

## Acceptance criteria

- All the failing tests above pass.
- All other 122 tests in the suite keep passing.
- Only `shop/cart.py` is changed; the tests are not edited.
