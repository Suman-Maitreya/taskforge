# Implement `QueryInstance.__and__`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** medium

## Background

The method `QueryInstance.__and__` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def __and__(self, other: 'QueryInstance') -> 'QueryInstance':
        # We use a frozenset for the hash as the AND operation is commutative
        # (a & b == b & a) and the frozenset does not consider the order of
        # elements
```

## Expected behaviour

No docstring is provided. Work out the expected behaviour from how the rest of the codebase uses this method and from the acceptance tests below.

## Acceptance criteria

These 4 test(s) currently fail and must pass:

- `tests/test_queries.py::test_and` (and)
- `tests/test_queries.py::test_hash` (hash)
- `tests/test_queries.py::test_not` (not)
- `tests/test_queries.py::test_path_and` (path and)

All other 200 tests in the suite must keep passing. Only change `tinydb/queries.py`.
