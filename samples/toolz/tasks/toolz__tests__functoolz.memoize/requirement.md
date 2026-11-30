# Write tests for `memoize`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/functoolz.py` · **Type:** write tests

## Background

The tests that covered the function `memoize` have been deleted from `toolz/tests/test_curried_doctests.py`, `toolz/tests/test_functoolz.py` (10 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
@curry
def memoize(func, cache=None, key=None):
```

## Documented behaviour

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

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `memoize`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
