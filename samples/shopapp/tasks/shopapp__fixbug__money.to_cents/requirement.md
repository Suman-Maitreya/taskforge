# Fix a bug in `to_cents`

**Codebase:** shopapp 1.0.0 · **File:** `shop/money.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the function `to_cents` in `shop/money.py` no longer behaves as documented. 6 test(s) that exercise it now fail. The regression is a small change somewhere inside `to_cents`; the rest of the codebase is correct.

## Failing tests

- `tests/test_money.py::test_to_cents_strings[ 3.10 -310]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[$1,299.99-129999]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[-5.25--525]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[0.07-7]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[12.5-1250]` (to cents strings)
- `tests/test_money.py::test_to_cents_strings[12.50-1250]` (to cents strings)

## Acceptance criteria

- All the failing tests above pass.
- All other 117 tests in the suite keep passing.
- Only `shop/money.py` is changed; the tests are not edited.
