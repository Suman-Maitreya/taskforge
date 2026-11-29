# Fix a bug in `delivery_days`

**Codebase:** shopapp 1.0.0 · **File:** `shop/shipping.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `delivery_days` in `shop/shipping.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `delivery_days`; the rest of the codebase is correct.

## Failing tests

- `tests/test_shipping.py::test_delivery_days` (delivery days)

## Acceptance criteria

- All the failing tests above pass.
- All other 122 tests in the suite keep passing.
- Only `shop/shipping.py` is changed; the tests are not edited.
