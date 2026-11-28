# Implement `Query.matches`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.matches` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def matches(self, regex: str, flags: int = 0) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Run a regex test against a dict value (whole string has to match).
>
> >>> Query().f1.matches(r'^\w+$')
>
> :param regex: The regular expression to use for matching
> :param flags: regex flags to pass to ``re.match``

## Acceptance criteria

These 4 test(s) currently fail and must pass:

- `tests/test_queries.py::test_all` (all)
- `tests/test_queries.py::test_any` (any)
- `tests/test_queries.py::test_has` (has)
- `tests/test_queries.py::test_regex` (regex)

All other 200 tests in the suite must keep passing. Only change `tinydb/queries.py`.
