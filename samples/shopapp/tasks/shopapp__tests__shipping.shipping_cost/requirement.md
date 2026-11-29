# Write tests for `shipping_cost`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/shipping.py` · **Type:** write tests

## Background

The tests that covered the function `shipping_cost` have been deleted from `tests/test_orders.py`, `tests/test_shipping.py` (13 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def shipping_cost(grams: int, zone: str, subtotal: int, express: bool = False) -> int:
```

## Documented behaviour

> Shipping in cents. Base price per zone covers the first kilo; each started
> 500 g beyond that adds a surcharge. Local and domestic orders with a subtotal of
> at least ``FREE_SHIPPING_OVER`` ship free unless express. Express doubles the price.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `shipping_cost`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
