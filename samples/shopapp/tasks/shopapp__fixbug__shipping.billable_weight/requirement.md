# Fix a bug in `billable_weight`

**Codebase:** shopapp 1.0.0 · **File:** `shop/shipping.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `billable_weight` in `shop/shipping.py` no longer behaves as documented. 5 test(s) that exercise it now fail. The regression is a small change somewhere inside `billable_weight`; the rest of the codebase is correct.

## Failing tests

- `tests/test_orders.py::test_price_express` (price express)
- `tests/test_shipping.py::test_billable_weight[1000-1000]` (billable weight)
- `tests/test_shipping.py::test_billable_weight[101-200]` (billable weight)
- `tests/test_shipping.py::test_billable_weight[999-1000]` (billable weight)
- `tests/test_shipping.py::test_surcharge_per_started_500g` (surcharge per started 500g)

## Acceptance criteria

- All the failing tests above pass.
- All other 118 tests in the suite keep passing.
- Only `shop/shipping.py` is changed; the tests are not edited.
