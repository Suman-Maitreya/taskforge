# Implement `Query.fragment`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `Query.fragment` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def fragment(self, document: Mapping) -> QueryInstance:
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_queries.py::test_fragment` (fragment)
- `tests/test_queries.py::test_fragment_with_path` (fragment with path)

All other 202 tests in the suite must keep passing. Only change `tinydb/queries.py`.
