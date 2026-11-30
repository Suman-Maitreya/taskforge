# Fix a bug in `_check_sigspec`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the function `_check_sigspec` in `toolz/functoolz.py` no longer behaves as documented. 3 test(s) that exercise it now fail. The regression is a small change somewhere inside `_check_sigspec`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_inspect_args.py::test_inspect_signature_property` (inspect signature property)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_partial_py3` (introspect curry partial py3)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_valid_py3` (introspect curry valid py3)

## Acceptance criteria

- All the failing tests above pass.
- All other 184 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
