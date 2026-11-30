# Implement `memoize`

**Codebase:** toolz 1.2.0 · **File:** `toolz/functoolz.py` · **Type:** implement feature · **Difficulty:** hard

## Background

The function `memoize` in `toolz/functoolz.py` has been stubbed out and currently raises `NotImplementedError`. Implement it so the behaviour described below works again.

## Signature

```python
@curry
def memoize(func, cache=None, key=None):
```

## Expected behaviour

The docstring in the stub describes the contract:

> Cache a function's result for speedy future evaluation
>
> Considerations:
>     Trades memory for speed.
>     Only use on pure functions.
>
> >>> def add(x, y):  return x + y
> >>> add = memoize(add)
>
> Or use as a decorator
>
> >>> @memoize
> ... def add(x, y):
> ...     return x + y
>
> Use the ``cache`` keyword to provide a dict-like object as an initial cache
>
> >>> @memoize(cache={(1, 2): 3})
> ... def add(x, y):
> ...     return x + y
>
> Note that the above works as a decorator because ``memoize`` is curried.
>
> It is also possible to provide a ``key(args, kwargs)`` function that
> calculates keys used for the cache, which receives an ``args`` tuple and
> ``kwargs`` dict as input, and must return a hashable value.  However,
> the default key function should be sufficient most of the time.
>
> >>> # Use key function that ignores extraneous keyword arguments
> >>> @memoize(key=lambda args, kwargs: args)
> ... def add(x, y, verbose=False):
> ...     if verbose:
> ...         print('Calculating %s + %s' % (x, y))
> ...     return x + y

## Acceptance criteria

These 10 test(s) currently fail and must pass:

- `toolz/tests/test_curried_doctests.py::test_doctests` (doctests)
- `toolz/tests/test_functoolz.py::test_memoize` (memoize)
- `toolz/tests/test_functoolz.py::test_memoize_curried` (memoize curried)
- `toolz/tests/test_functoolz.py::test_memoize_curry_cache` (memoize curry cache)
- `toolz/tests/test_functoolz.py::test_memoize_key` (memoize key)
- `toolz/tests/test_functoolz.py::test_memoize_key_signature` (memoize key signature)
- `toolz/tests/test_functoolz.py::test_memoize_kwargs` (memoize kwargs)
- `toolz/tests/test_functoolz.py::test_memoize_on_classmethods` (memoize on classmethods)
- `toolz/tests/test_functoolz.py::test_memoize_partial` (memoize partial)
- `toolz/tests/test_functoolz.py::test_memoize_wrapped` (memoize wrapped)

All other 177 tests in the suite must keep passing. Only change `toolz/functoolz.py`.
