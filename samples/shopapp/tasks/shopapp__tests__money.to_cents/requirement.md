# Write tests for `to_cents`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/money.py` · **Type:** write tests

## Background

The tests that covered the function `to_cents` have been deleted from `tests/test_money.py` (13 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def to_cents(amount: str | int | float) -> int:
```

## Documented behaviour

> Parse ``"12.50"``, ``12.5`` or ``12`` into cents (1250).
>
> Strings may carry a leading currency symbol and thousands separators,
> e.g. ``"$1,299.99"``. More than two decimal places is an error.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `to_cents`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
