# Fix a bug in `interleave`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** fix bug · **Difficulty:** medium

## Bug report

After a recent change, the function `interleave` in `toolz/itertoolz.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `interleave`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_itertoolz.py::test_interleave` (interleave)

## Acceptance criteria

- All the failing tests above pass.
- All other 186 tests in the suite keep passing.
- Only `toolz/itertoolz.py` is changed; the tests are not edited.
