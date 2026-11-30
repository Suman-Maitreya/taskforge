# Fix a bug in `curry.__get__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `curry.__get__` in `toolz/functoolz.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `curry.__get__`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_functoolz.py::test_curry_on_classmethods` (curry on classmethods)
- `toolz/tests/test_serialization.py::test_curried_qualname` (curried qualname)

## Acceptance criteria

- All the failing tests above pass.
- All other 185 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
