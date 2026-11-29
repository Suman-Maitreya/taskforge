# Fix a bug in `split_evenly`

**Codebase:** shopapp 1.0.0 · **File:** `shop/money.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `split_evenly` in `shop/money.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `split_evenly`; the rest of the codebase is correct.

## Failing tests

- `tests/test_money.py::test_split_evenly` (split evenly)

## Acceptance criteria

- All the failing tests above pass.
- All other 122 tests in the suite keep passing.
- Only `shop/money.py` is changed; the tests are not edited.
