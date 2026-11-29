# Write tests for `Checkout.price`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/orders.py` · **Type:** write tests

## Background

The tests that covered the method `Checkout.price` have been deleted from `tests/test_orders.py` (12 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def price(self, cart: Cart, code_texts: list[str], today: date,
              express: bool = False) -> Order:
```

## Documented behaviour

> Price a cart without touching stock. Tax is charged on what the customer
> pays for goods after discounts, line by line.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `Checkout.price`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
