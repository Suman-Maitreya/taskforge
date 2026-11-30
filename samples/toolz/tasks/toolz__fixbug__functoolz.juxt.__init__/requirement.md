# Fix a bug in `juxt.__init__`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** easy

## Bug report

After a recent change, the method `juxt.__init__` in `toolz/functoolz.py` no longer behaves as documented. 1 test(s) that exercise it now fail. The regression is a small change somewhere inside `juxt.__init__`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_functoolz.py::test_juxt_generator_input` (juxt generator input)

## Acceptance criteria

- All the failing tests above pass.
- All other 186 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
