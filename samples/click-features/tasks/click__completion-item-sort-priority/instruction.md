# Support priority-based sorting for completion items

Currently, completions are usually returned in the order they are defined or alphabetically by the shell, which isn't always ideal for UX. This feature introduces a `priority` attribute to `CompletionItem` to allow Click to sort candidates before passing them to the shell.

## Behaviour

- Add an optional `priority: int | None = None` parameter to the `CompletionItem` constructor.
- Store `priority` as a first-class attribute on `CompletionItem` (added to `__slots__`).
- Modify `ShellComplete.complete` to sort the `completions` list before formatting.
- The sorting logic must be: items with a higher `priority` value appear first; items with the same priority (or `None`) maintain their relative order (stable sort).
- Default `priority` is `None`, which is treated as `0` for comparison purposes.

## Constraints

- Existing behaviour of click and all existing tests must keep working.
- Do not add new dependencies.
