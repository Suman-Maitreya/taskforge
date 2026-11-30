# Fix a bug in `compose`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the function `compose` in `toolz/functoolz.py` no longer behaves as documented. 5 test(s) that exercise it now fail. The regression is a small change somewhere inside `compose`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_functoolz.py::test_complement` (complement)
- `toolz/tests/test_functoolz.py::test_compose` (compose)
- `toolz/tests/test_functoolz.py::test_compose_annotations` (compose annotations)
- `toolz/tests/test_functoolz.py::test_compose_left` (compose left)
- `toolz/tests/test_functoolz.py::test_compose_metadata` (compose metadata)

## Acceptance criteria

- All the failing tests above pass.
- All other 182 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
