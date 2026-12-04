# Add epilog support to UsageError for additional troubleshooting info

Users often want to provide specific troubleshooting links or contact info when a command is used incorrectly. This feature adds an optional 'epilog' attribute to UsageError that is printed after the error message and help hint.

## Behaviour

- UsageError and its subclasses (BadParameter, etc.) accept an optional 'epilog' string in their __init__.
- If 'epilog' is provided, UsageError.show() prints it on a new line after the main error message.
- The epilog is subject to the same color settings as the rest of the error output.
- If 'epilog' is None (the default), the output remains identical to current behavior.
- The epilog is stored as an attribute 'self.epilog' on the exception instance.

## Constraints

- Existing behaviour of click and all existing tests must keep working.
- Do not add new dependencies.
