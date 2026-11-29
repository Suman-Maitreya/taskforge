# Fix a bug in `Order.advance`

**Codebase:** shopapp 1.0.0 · **File:** `shop/orders.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Order.advance` in `shop/orders.py` no longer behaves as documented. 5 test(s) that exercise it now fail. The regression is a small change somewhere inside `Order.advance`; the rest of the codebase is correct.

## Failing tests

- `tests/test_orders.py::test_order_bad_transitions[path0-shipped]` (order bad transitions)
- `tests/test_orders.py::test_order_bad_transitions[path1-cancelled]` (order bad transitions)
- `tests/test_orders.py::test_order_bad_transitions[path2-paid]` (order bad transitions)
- `tests/test_orders.py::test_order_bad_transitions[path3-delivered]` (order bad transitions)
- `tests/test_orders.py::test_order_status_flow` (order status flow)

## Acceptance criteria

- All the failing tests above pass.
- All other 118 tests in the suite keep passing.
- Only `shop/orders.py` is changed; the tests are not edited.
