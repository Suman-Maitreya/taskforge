# Fix a bug in `format_cents`

**Codebase:** shopapp 1.0.0 · **File:** `shop/money.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `format_cents` in `shop/money.py` no longer behaves as documented. 4 test(s) that exercise it now fail. The regression is a small change somewhere inside `format_cents`; the rest of the codebase is correct.

## Failing tests

- `tests/test_money.py::test_format_cents[-500--$5.00]` (format cents)
- `tests/test_money.py::test_format_cents[100000000-$1,000,000.00]` (format cents)
- `tests/test_money.py::test_format_cents[1250-$12.50]` (format cents)
- `tests/test_money.py::test_format_cents[129999-$1,299.99]` (format cents)

## Acceptance criteria

- All the failing tests above pass.
- All other 119 tests in the suite keep passing.
- Only `shop/money.py` is changed; the tests are not edited.
