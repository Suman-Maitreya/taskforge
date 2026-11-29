# Write tests for `Cart.set_qty`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/cart.py` · **Type:** write tests

## Background

The tests that covered the method `Cart.set_qty` have been deleted from `tests/test_cart.py` (2 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def set_qty(self, sku: str, qty: int) -> None:
```

## Documented behaviour

> Set a line's quantity; 0 removes the line.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `Cart.set_qty`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
