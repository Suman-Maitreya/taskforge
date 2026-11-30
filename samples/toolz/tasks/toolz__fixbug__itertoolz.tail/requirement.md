# Fix a bug in `tail`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `tail` in `toolz/itertoolz.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `tail`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_itertoolz.py::test_last` (last)
- `toolz/tests/test_itertoolz.py::test_tail` (tail)

## Acceptance criteria

- All the failing tests above pass.
- All other 185 tests in the suite keep passing.
- Only `toolz/itertoolz.py` is changed; the tests are not edited.
