# Write tests for `best_combination`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/discounts.py` · **Type:** write tests

## Background

The tests that covered the function `best_combination` have been deleted from `tests/test_discounts.py`, `tests/test_orders.py` (14 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def best_combination(codes: list[DiscountCode], cart: Cart) -> tuple[list[DiscountCode], int]:
```

## Documented behaviour

> Choose which codes to apply: all stackable codes together, or the single best
> non-stackable code, whichever saves more. Returns (codes, total discount); the
> total never exceeds the cart subtotal.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `best_combination`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
