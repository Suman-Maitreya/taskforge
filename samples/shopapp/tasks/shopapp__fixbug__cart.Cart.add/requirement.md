# Fix a bug in `Cart.add`

**Codebase:** shopapp 1.0.0 · **File:** `shop/cart.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the method `Cart.add` in `shop/cart.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `Cart.add`; the rest of the codebase is correct.

## Failing tests

- `tests/test_cart.py::test_add_max_per_line` (add max per line)
- `tests/test_cart.py::test_add_merges_lines` (add merges lines)

## Acceptance criteria

- All the failing tests above pass.
- All other 121 tests in the suite keep passing.
- Only `shop/cart.py` is changed; the tests are not edited.
