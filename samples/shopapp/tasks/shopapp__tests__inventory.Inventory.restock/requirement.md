# Write tests for `Inventory.restock`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/inventory.py` · **Type:** write tests

## Background

The tests that covered the method `Inventory.restock` have been deleted from `tests/test_inventory.py` (3 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def restock(self, sku: str, qty: int) -> int:
```

## Documented behaviour

> Add ``qty`` units and return the new on-hand count.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `Inventory.restock`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
