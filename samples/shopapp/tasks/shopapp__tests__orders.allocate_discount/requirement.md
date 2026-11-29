# Write tests for `allocate_discount`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/orders.py` · **Type:** write tests

## Background

The tests that covered the function `allocate_discount` have been deleted from `tests/test_orders.py` (13 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def allocate_discount(discount: int, lines: list[tuple[str, int]]) -> list[int]:
```

## Documented behaviour

> Spread ``discount`` over ``(category, amount)`` lines in proportion to their
> amounts, in whole cents, summing exactly to ``discount``. Leftover cents go to
> the largest lines first.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `allocate_discount`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
