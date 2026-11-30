# Fix a bug in `topk`

**Codebase:** toolz 1.2.0 · **File:** `toolz/itertoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `topk` in `toolz/itertoolz.py` no longer behaves as documented. 2 test(s) that exercise it now fail. The regression is a small change somewhere inside `topk`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_itertoolz.py::test_topk` (topk)
- `toolz/tests/test_itertoolz.py::test_topk_is_stable` (topk is stable)

## Acceptance criteria

- All the failing tests above pass.
- All other 185 tests in the suite keep passing.
- Only `toolz/itertoolz.py` is changed; the tests are not edited.
