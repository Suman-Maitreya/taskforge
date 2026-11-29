# Write tests for `format_cents`

**Codebase:** shopapp 1.0.0 · **File under test:** `shop/money.py` · **Type:** write tests

## Background

The tests that covered the function `format_cents` have been deleted from `tests/test_money.py` (6 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def format_cents(cents: int) -> str:
```

## Documented behaviour

> Render cents as ``"$1,299.99"``; negative amounts as ``"-$5.00"``.

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 3 hidden faulty versions of `format_cents`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 3. Your score is the number caught with your tests added; the task is solved at 3 of 3.
- Only add or change test files. Do not change the code under test.
