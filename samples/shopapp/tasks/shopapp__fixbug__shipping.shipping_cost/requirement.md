# Fix a bug in `shipping_cost`

**Codebase:** shopapp 1.0.0 · **File:** `shop/shipping.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the function `shipping_cost` in `shop/shipping.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `shipping_cost`; the rest of the codebase is correct.

## Failing tests

- `tests/test_shipping.py::test_free_shipping_threshold` (free shipping threshold)

## Acceptance criteria

- All the failing tests above pass.
- All other 122 tests in the suite keep passing.
- Only `shop/shipping.py` is changed; the tests are not edited.
