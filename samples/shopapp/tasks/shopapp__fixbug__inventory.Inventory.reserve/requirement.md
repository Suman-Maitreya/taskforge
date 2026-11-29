# Fix a bug in `Inventory.reserve`

**Codebase:** shopapp 1.0.0 · **File:** `shop/inventory.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Inventory.reserve` in `shop/inventory.py` no longer behaves as documented. 3 test(s) that exercise it now fail. The regression is a small change somewhere inside `Inventory.reserve`; the rest of the codebase is correct.

## Failing tests

- `tests/test_inventory.py::test_release_more_than_reserved` (release more than reserved)
- `tests/test_inventory.py::test_reserve_too_many_reserves_nothing` (reserve too many reserves nothing)
- `tests/test_orders.py::test_place_counts_code_uses` (place counts code uses)

## Acceptance criteria

- All the failing tests above pass.
- All other 120 tests in the suite keep passing.
- Only `shop/inventory.py` is changed; the tests are not edited.
