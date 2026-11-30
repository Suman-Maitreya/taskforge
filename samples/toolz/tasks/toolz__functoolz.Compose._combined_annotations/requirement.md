# Implement `Compose._combined_annotations`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The method `Compose._combined_annotations` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
    def _combined_annotations(self, annotation_format=None):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Combined type annotations for the composed callable.
>
> Parameter annotations come from the first function applied in the
> composition, and the return annotation comes from the last function
> applied, as ``inspect.signature`` reports them (so this agrees with
> ``__signature__``).  Functions without a signature contribute nothing.
>
> ``annotation_format`` (Python 3.14+) is passed to
> ``inspect.signature``.  With ``FORWARDREF`` or ``STRING``, which must
> not raise ``NameError``, a function whose ``__signature__`` evaluates
> annotations eagerly (e.g. ``curry``) and fails also contributes
> nothing.
>
> String annotations are returned as-is; ``typing.get_type_hints``
> evaluates them in the namespace of the first function.

## Acceptance criteria

These 2 test(s) currently fail and must pass:

- `toolz/tests/test_functoolz.py::test_compose_annotations` (compose annotations)
- `toolz/tests/test_functoolz.py::test_compose_metadata` (compose metadata)

All other 185 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
