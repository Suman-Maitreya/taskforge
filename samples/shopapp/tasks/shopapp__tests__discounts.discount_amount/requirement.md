# Write tests for `discount_amount`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/discounts.py` · **Type:** write tests

## Background

The tests that covered the function `discount_amount` have been deleted from `tests/test_discounts.py`, `tests/test_orders.py` (14 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def discount_amount(code: DiscountCode, cart: Cart) -> int:
```

## Documented behaviour

> Cents taken off the cart's subtotal by this code (never more than the
> eligible subtotal). Free shipping codes take nothing off the subtotal.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `discount_amount`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
