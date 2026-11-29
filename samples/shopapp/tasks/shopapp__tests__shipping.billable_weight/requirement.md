# Write tests for `billable_weight`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/shipping.py` · **Type:** write tests

## Background

The tests that covered the function `billable_weight` have been deleted from `tests/test_orders.py`, `tests/test_shipping.py` (15 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def billable_weight(grams: int) -> int:
```

## Documented behaviour

> Weight rounded up to the next 100 g; anything under 100 g counts as 100 g.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `billable_weight`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
