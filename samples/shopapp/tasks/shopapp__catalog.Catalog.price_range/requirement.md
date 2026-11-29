# Implement `Catalog.price_range`

**Codebase:** shopapp 1.0.0 · **File:** `shop/catalog.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Catalog.price_range` in `shop/catalog.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def price_range(self, low: int, high: int) -> list[Product]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Products priced from ``low`` to ``high`` cents inclusive, cheapest first.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_catalog.py::test_price_range_inclusive` (price range inclusive)
- `tests/test_catalog.py::test_price_range_rejects_inverted` (price range rejects inverted)

All other 121 tests in the suite must keep passing. Only change `shop/catalog.py`.
