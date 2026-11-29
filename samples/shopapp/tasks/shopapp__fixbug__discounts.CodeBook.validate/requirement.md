# Fix a bug in `CodeBook.validate`

**Codebase:** shopapp 1.0.0 · **File:** `shop/discounts.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `CodeBook.validate` in `shop/discounts.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `CodeBook.validate`; the rest of the codebase is correct.

## Failing tests

- `tests/test_discounts.py::test_validate_min_subtotal_exact` (validate min subtotal exact)

## Acceptance criteria

- All the failing tests above pass.
- All other 122 tests in the suite keep passing.
- Only `shop/discounts.py` is changed; the tests are not edited.
