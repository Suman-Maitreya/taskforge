# Write tests for `Checkout.place`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/orders.py` · **Type:** write tests

## Background

The tests that covered the method `Checkout.place` have been deleted from `tests/test_orders.py` (3 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def place(self, cart: Cart, code_texts: list[str], today: date,
              express: bool = False) -> Order:
```

## Documented behaviour

> Price the cart, reserve stock for every line (all or nothing), count code
> uses and give the order a number.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 2 hidden faulty versions of `Checkout.place`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 2. Your score is the number caught with your tests added; the task is solved at 2 of 2.
- Only add or change test files. Do not change the code under test.
