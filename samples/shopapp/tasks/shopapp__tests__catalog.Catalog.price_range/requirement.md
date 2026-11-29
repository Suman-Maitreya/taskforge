# Write tests for `Catalog.price_range`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/catalog.py` · **Type:** write tests

## Background

The tests that covered the method `Catalog.price_range` have been deleted from `tests/test_catalog.py` (2 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def price_range(self, low: int, high: int) -> list[Product]:
```

## Documented behaviour

> Products priced from ``low`` to ``high`` cents inclusive, cheapest first.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 2 hidden faulty versions of `Catalog.price_range`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 2. Your score is the number caught with your tests added; the task is solved at 2 of 2.
- Only add or change test files. Do not change the code under test.
