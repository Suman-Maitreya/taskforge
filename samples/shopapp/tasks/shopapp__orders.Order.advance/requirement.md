# Implement `Order.advance`

**Codebase:** shopapp 1.0.0 · **File:** `shop/orders.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Order.advance` in `shop/orders.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def advance(self, new_status: str) -> None:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Move to ``new_status`` if the transition is allowed, else raise ``ValueError``.

## Acceptance criteria

These 5 test(s) currently fail and must pass:

- `tests/test_orders.py::test_order_bad_transitions[path0-shipped]` (order bad transitions)
- `tests/test_orders.py::test_order_bad_transitions[path1-cancelled]` (order bad transitions)
- `tests/test_orders.py::test_order_bad_transitions[path2-paid]` (order bad transitions)
- `tests/test_orders.py::test_order_bad_transitions[path3-delivered]` (order bad transitions)
- `tests/test_orders.py::test_order_status_flow` (order status flow)

All other 118 tests in the suite must keep passing. Only change `shop/orders.py`.
