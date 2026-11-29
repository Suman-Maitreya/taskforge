# Implement `Inventory.release`

**Codebase:** shopapp 1.0.0 · **File:** `shop/inventory.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Inventory.release` in `shop/inventory.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def release(self, sku: str, qty: int) -> None:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Give back ``qty`` reserved units (e.g. a cancelled order).

## Acceptance criteria

These 5 test(s) currently fail and must pass:

- `tests/test_inventory.py::test_commit_needs_reservation` (commit needs reservation)
- `tests/test_inventory.py::test_commit_removes_stock` (commit removes stock)
- `tests/test_inventory.py::test_release` (release)
- `tests/test_inventory.py::test_release_more_than_reserved` (release more than reserved)
- `tests/test_orders.py::test_place_out_of_stock_reserves_nothing` (place out of stock reserves nothing)

All other 118 tests in the suite must keep passing. Only change `shop/inventory.py`.
