# Write tests for `bogo_discount`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/discounts.py` · **Type:** write tests

## Background

The tests that covered the function `bogo_discount` have been deleted from `tests/test_discounts.py` (5 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def bogo_discount(code: DiscountCode, cart: Cart) -> int:
```

## Documented behaviour

> Buy ``code.buy`` get ``code.get`` free among eligible units: every group of
> ``buy + get`` units makes its ``get`` cheapest units free.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `bogo_discount`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
