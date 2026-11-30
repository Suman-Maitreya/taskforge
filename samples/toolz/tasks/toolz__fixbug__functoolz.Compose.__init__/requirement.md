# Fix a bug in `Compose.__init__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `Compose.__init__` in `toolz/functoolz.py` no longer behaves as documented. 6 test(s) that exercise it now fail. The regression is a small change somewhere inside `Compose.__init__`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_functoolz.py::test_complement` (complement)
- `toolz/tests/test_functoolz.py::test_compose` (compose)
- `toolz/tests/test_functoolz.py::test_compose_annotations` (compose annotations)
- `toolz/tests/test_functoolz.py::test_compose_left` (compose left)
- `toolz/tests/test_functoolz.py::test_compose_metadata` (compose metadata)
- `toolz/tests/test_serialization.py::test_complement` (complement)

## Acceptance criteria

- All the failing tests above pass.
- All other 181 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
