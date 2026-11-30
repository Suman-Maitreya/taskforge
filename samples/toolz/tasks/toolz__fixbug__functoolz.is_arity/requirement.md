# Fix a bug in `is_arity`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** fix bug · **Difficulty:** hard

## Bug report

After a recent change, the function `is_arity` in `toolz/functoolz.py` no longer behaves as documented. 5 test(s) that exercise it now fail. The regression is a small change somewhere inside `is_arity`; the rest of the codebase is correct.

## Failing tests

- `toolz/tests/test_functoolz.py::test_memoize_curry_cache` (memoize curry cache)
- `toolz/tests/test_functoolz.py::test_memoize_key_signature` (memoize key signature)
- `toolz/tests/test_inspect_args.py::test_introspect_curry_py3` (introspect curry py3)
- `toolz/tests/test_inspect_args.py::test_is_arity` (is arity)
- `toolz/tests/test_signatures.py::test_for_coverage` (for coverage)

## Acceptance criteria

- All the failing tests above pass.
- All other 182 tests in the suite keep passing.
- Only `toolz/functoolz.py` is changed; the tests are not edited.
