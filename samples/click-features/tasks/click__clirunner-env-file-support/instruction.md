# Add env_file support to CliRunner.invoke

Users often need to test commands that rely on environment variables defined in a file (like .env). This feature allows passing a file path or file-like object to populate the environment for a specific invocation.

## Behaviour

- Add an 'env_file' parameter to CliRunner.invoke that accepts a path-like object or a text stream.
- The file must be parsed as simple 'KEY=VALUE' pairs, ignoring lines starting with '#' and empty lines.
- Values in 'env_file' are merged into the environment after the runner's default 'env' but before the 'env' parameter passed to 'invoke'.
- If a line in the file does not contain an '=' character, it should be ignored or treated as an empty value.
- The 'env_file' parameter defaults to None.

## Constraints

- Existing behaviour of click and all existing tests must keep working.
- Do not add new dependencies.
