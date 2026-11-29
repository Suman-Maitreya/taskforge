# Implement `delivery_days`

**Codebase:** shopapp 1.0.0 · **File:** `shop/shipping.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The function `delivery_days` in `shop/shipping.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
def delivery_days(zone: str, express: bool = False) -> tuple[int, int]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> (earliest, latest) business days to deliver.

## Acceptance criteria

These 1 test(s) currently fail and must pass:

- `tests/test_shipping.py::test_delivery_days` (delivery days)

All other 122 tests in the suite must keep passing. Only change `shop/shipping.py`.
