# Write tests for `DiscountCode.is_active`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/discounts.py` · **Type:** write tests

## Background

The tests that covered the method `DiscountCode.is_active` have been deleted from `tests/test_discounts.py`, `tests/test_orders.py` (13 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def is_active(self, today: date) -> bool:
```

## Documented behaviour

> Inside its date window (both ends inclusive) and not used up.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `DiscountCode.is_active`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
