# Write tests for `get`

**Codebase:** toolz 1.2.0 · **File under test:** `toolz/itertoolz.py` · **Type:** write tests

## Background

The tests that covered the function `get` have been deleted from `toolz/tests/test_itertoolz.py` (1 test case(s)). Write new tests for it. Put them in those files or in a new file under the tests folder.

## Signature

```python
def get(ind, seq, default=no_default):
```

## Documented behaviour

> Get element in a sequence or dict
>
> Provides standard indexing
>
> >>> get(1, 'ABC')       # Same as 'ABC'[1]
> 'B'
>
> Pass a list to get multiple values
>
> >>> get([1, 2], 'ABC')  # ('ABC'[1], 'ABC'[2])
> ('B', 'C')
>
> Works on any value that supports indexing/getitem
> For example here we see that it works with dictionaries
>
> >>> phonebook = {'Alice':  '555-1234',
> ...              'Bob':    '555-5678',
> ...              'Charlie':'555-9999'}
> >>> get('Alice', phonebook)
> '555-1234'
>
> >>> get(['Alice', 'Bob'], phonebook)
> ('555-1234', '555-5678')
>
> Provide a default for missing values
>
> >>> get(['Alice', 'Dennis'], phonebook, None)
> ('555-1234', None)
>
> See Also:
>     pluck

## How this is graded

- Your tests, and the rest of the suite, must pass on the current code.
- They are then run against 4 hidden faulty versions of `get`, each with one small bug. A version counts as caught if at least one test fails.
- The remaining suite already catches 0 of the 4. Your score is the number caught with your tests added; the task is solved at 4 of 4.
- Only add or change test files. Do not change the code under test.
