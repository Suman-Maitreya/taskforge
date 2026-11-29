# Fix a bug in `Inventory.restock`

**Codebase:** shopapp 1.0.0 · **File:** `shop/inventory.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Inventory.restock` in `shop/inventory.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `Inventory.restock`; the rest of the codebase is correct.

## Failing tests

- `tests/test_inventory.py::test_restock` (restock)

## Acceptance criteria

- All the failing tests above pass.
- All other 122 tests in the suite keep passing.
- Only `shop/inventory.py` is changed; the tests are not edited.
