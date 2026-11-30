# Fix a bug in `curry.__reduce__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the method `curry.__reduce__` in `toolz/functoolz.py` no longer behaves as documented. 3 test(s) that exercise it now fail. The regression is a small change somewhere inside `curry.__reduce__`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_serialization.py::test_curried_exceptions` (curried exceptions)
- `toolz/tests/test_serialization.py::test_curried_qualname` (curried qualname)
- `toolz/tests/test_serialization.py::test_flip` (flip)

## Acceptance criteria

- All the failing tests above pass.
- All other 184 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
