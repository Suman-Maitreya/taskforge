# Write tests for `Compose._combined_annotations`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/functoolz.py` · **Type:** write tests

## Background

The tests that covered the method `Compose._combined_annotations` have been deleted from `toolz/tests/test_functoolz.py` (2 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
    def _combined_annotations(self, annotation_format=None):
```

## Documented behaviour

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

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `Compose._combined_annotations`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
