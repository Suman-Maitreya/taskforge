# Fix a bug in `memoize`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the function `memoize` in `toolz/functoolz.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `memoize`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_functoolz.py::test_memoize_key_signature` (memoize key signature)
- `toolz/tests/test_functoolz.py::test_memoize_kwargs` (memoize kwargs)

## Acceptance criteria

- All the failing tests above pass.
- All other 185 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
