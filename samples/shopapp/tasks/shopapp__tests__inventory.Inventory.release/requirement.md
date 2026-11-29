# Write tests for `Inventory.release`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/inventory.py` · **Type:** write tests

## Background

The tests that covered the method `Inventory.release` have been deleted from `tests/test_inventory.py`, `tests/test_orders.py` (5 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def release(self, sku: str, qty: int) -> None:
```

## Documented behaviour

> Give back ``qty`` reserved units (e.g. a cancelled order).

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `Inventory.release`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
