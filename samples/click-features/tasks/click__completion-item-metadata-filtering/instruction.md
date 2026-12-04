# Add metadata filtering to ShellComplete.get_completions

Users often want to filter completion candidates based on custom metadata attached to CompletionItem objects before they are sent to the shell. This feature adds a hook to the ShellComplete class to allow subclasses or custom implementations to filter items based on their attributes.

## Behaviour

- Add a method `ShellComplete.filter_completions(completions, incomplete)` that returns a filtered list of `CompletionItem`.
- The default implementation of `filter_completions` returns all items that start with the `incomplete` string (case-sensitive).
- Update `ShellComplete.complete` to call `self.filter_completions` on the result of `self.get_completions` before formatting.
- Allow `CompletionItem` to store a `hidden` boolean in `kwargs` which, if true, causes the default `filter_completions` to exclude it.
- Ensure that if `incomplete` is empty, all non-hidden items are returned by default.

## Constraints

- Existing behaviour of click and all existing tests must keep working.
- Do not add new dependencies.
