# Implement `Catalog.search`

**Codebase:** shopapp 1.0.0 · **File:** `shop/catalog.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Catalog.search` in `shop/catalog.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def search(self, text: str) -> list[Product]:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Products whose name contains ``text`` (case-insensitive), sorted by name.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_catalog.py::test_search_case_insensitive_sorted` (search case insensitive sorted)
- `tests/test_catalog.py::test_search_matches_substring` (search matches substring)

All other 121 tests in the suite must keep passing. Only change `shop/catalog.py`.
