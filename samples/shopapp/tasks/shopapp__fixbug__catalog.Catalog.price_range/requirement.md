# Fix a bug in `Catalog.price_range`

**Codebase:** shopapp 1.0.0 · **File:** `shop/catalog.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Catalog.price_range` in `shop/catalog.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `Catalog.price_range`; the rest of the codebase is correct.

## Failing tests

- `tests/test_catalog.py::test_price_range_inclusive` (price range inclusive)

## Acceptance criteria

- All the failing tests above pass.
- All other 122 tests in the suite keep passing.
- Only `shop/catalog.py` is changed; the tests are not edited.
