# Write tests for `delivery_days`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/shipping.py` · **Type:** write tests

## Background

The tests that covered the function `delivery_days` have been deleted from `tests/test_shipping.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def delivery_days(zone: str, express: bool = False) -> tuple[int, int]:
```

## Documented behaviour

> (earliest, latest) business days to deliver.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `delivery_days`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
