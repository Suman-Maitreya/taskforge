# Implement `Query.search`

**Codebase:** tinydb 4.8.2 · **File:** `tinydb/queries.py` · **Type:** implement feature · **Difficulty:** easy

## Background

The method `Query.search` in `tinydb/queries.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def search(self, regex: str, flags: int = 0) -> QueryInstance:
```

## Expected behaviour

The docstring in the stub describes the contract:

> Run a regex test against a dict value (only substring string has to
> match).
>
> >>> Query().f1.search(r'^\w+$')
>
> :param regex: The regular expression to use for matching
> :param flags: regex flags to pass to ``re.match``

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `tests/test_queries.py::test_has` (has)
- `tests/test_queries.py::test_regex` (regex)

All other 202 tests in the suite must keep passing. Only change `tinydb/queries.py`.
