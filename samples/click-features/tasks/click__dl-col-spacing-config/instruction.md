# Expose column spacing configuration for definition lists

The spacing between the first column (options/commands) and the second column (descriptions) is currently hardcoded to 2. This feature allows users to customize this gap via the Context to improve readability for dense or sparse CLIs.

## Behaviour

- Add `help_column_spacing` to `Context` with a default value of 2.
- Update `Context.make_formatter` to pass this value to the `HelpFormatter` constructor.
- Add `col_spacing` as an attribute to `HelpFormatter`, initialized from the constructor.
- Modify `HelpFormatter.write_dl` to use `self.col_spacing` instead of the hardcoded default value in its signature and logic.
- Ensure `measure_table` logic remains compatible with variable spacing.

## Constraints

- Existing behaviour of click and all existing tests must keep working.
- Do not add new dependencies.
