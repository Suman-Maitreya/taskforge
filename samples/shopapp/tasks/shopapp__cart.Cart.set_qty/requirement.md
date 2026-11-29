# Implement `Cart.set_qty`

**Codebase:** shopapp 1.0.0 · **File:** `shop/cart.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Cart.set_qty` in `shop/cart.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def set_qty(self, sku: str, qty: int) -> None:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Set a line's quantity; 0 removes the line.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_cart.py::test_set_qty` (set qty)
- `tests/test_cart.py::test_set_qty_errors` (set qty errors)

All other 121 tests in the suite must keep passing. Only change `shop/cart.py`.
