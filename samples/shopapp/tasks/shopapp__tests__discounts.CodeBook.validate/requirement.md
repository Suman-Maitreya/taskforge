# Write tests for `CodeBook.validate`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/discounts.py` · **Type:** write tests

## Background

The tests that covered the method `CodeBook.validate` have been deleted from `tests/test_discounts.py`, `tests/test_orders.py` (11 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def validate(self, text: str, cart: Cart, today: date) -> DiscountCode:
```

## Documented behaviour

> Return the code if it can be used on this cart today, else raise ``InvalidCode``
> with the reason.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `CodeBook.validate`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
