# Implement `Checkout.place`

**Codebase:** shopapp 1.0.0 · **File:** `shop/orders.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Checkout.place` in `shop/orders.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def place(self, cart: Cart, code_texts: list[str], today: date,
              express: bool = False) -> Order:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Price the cart, reserve stock for every line (all or nothing), count code
> uses and give the order a number.

## Acceptance criteria

These 3 test(s) currently fail and must pass:

- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)
- `tests/test_orders.py::test_place_out_of_stock_reserves_nothing` (place out of stock reserves nothing)
- `tests/test_orders.py::test_place_reserves_stock_and_numbers_orders` (place reserves stock and numbers orders)

All other 120 tests in the suite must keep passing. Only change `shop/orders.py`.
