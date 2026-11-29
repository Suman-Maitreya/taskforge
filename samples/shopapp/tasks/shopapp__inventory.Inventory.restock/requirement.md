# Implement `Inventory.restock`

**Codebase:** shopapp 1.0.0 · **File:** `shop/inventory.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Inventory.restock` in `shop/inventory.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def restock(self, sku: str, qty: int) -> int:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Add ``qty`` units and return the new on-hand count.

## Acceptance criteria

These 3 test(s) currently fail and must pass:

- `tests/test_inventory.py::test_restock` (restock)
- `tests/test_inventory.py::test_restock_rejects_non_positive[-1]` (restock rejects non positive)
- `tests/test_inventory.py::test_restock_rejects_non_positive[0]` (restock rejects non positive)

All other 120 tests in the suite must keep passing. Only change `shop/inventory.py`.
