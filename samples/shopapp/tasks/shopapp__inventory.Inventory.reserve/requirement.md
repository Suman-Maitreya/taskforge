# Implement `Inventory.reserve`

**Codebase:** shopapp 1.0.0 · **File:** `shop/inventory.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Inventory.reserve` in `shop/inventory.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def reserve(self, sku: str, qty: int) -> None:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Hold ``qty`` units for a pending order. Raises ``OutOfStock`` if fewer
> than ``qty`` are available; nothing is reserved in that case.

## Acceptance criteria

These 11 test(s) currently fail and must pass:

- `tests/test_inventory.py::test_commit_removes_stock` (commit removes stock)
- `tests/test_inventory.py::test_low_stock` (low stock)
- `tests/test_inventory.py::test_release` (release)
- `tests/test_inventory.py::test_release_more_than_reserved` (release more than reserved)
- `tests/test_inventory.py::test_reserve_exactly_all` (reserve exactly all)
- `tests/test_inventory.py::test_reserve_reduces_available_not_on_hand` (reserve reduces available not on hand)
- `tests/test_inventory.py::test_reserve_rejects_zero` (reserve rejects zero)
- `tests/test_inventory.py::test_reserve_too_many_reserves_nothing` (reserve too many reserves nothing)
- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_place_out_of_stock_reserves_nothing` (place out of stock reserves nothing)
- `tests/test_orders.py::test_place_reserves_stock_and_numbers_orders` (place reserves stock and numbers orders)

All other 112 tests in the suite must keep passing. Only change `shop/inventory.py`.
