# R-Alpha TimeFlow

TimeFlow is an initial, local-only workspace snapshot utility. It stores a named list of application executable names and argument arrays under the user's configuration directory.

## Current scope

- Save a workspace from a user-supplied JSON file.
- List, inspect and delete named snapshots.
- Validate a snapshot before restore.
- Default restore mode is a dry run; launching requires explicit `--execute`.
- Launches use argument arrays with no shell, and only commands resolved through the current PATH.
- Snapshot writes use owner-only temporary files (`0600`) followed by atomic replacement.

## Example

Create `apps.json`:

```json
[
  {"executable": "firefox", "args": ["--new-window"]},
  {"executable": "code", "args": ["/home/user/projects/demo"]}
]
```

Save and inspect:

```bash
python3 desktop/tools/ralpha-timeflow.py save research apps.json
python3 desktop/tools/ralpha-timeflow.py list
python3 desktop/tools/ralpha-timeflow.py show research
python3 desktop/tools/ralpha-timeflow.py restore research
```

Only after reviewing the dry-run output, launch explicitly:

```bash
python3 desktop/tools/ralpha-timeflow.py restore research --execute
```

## Security and limitations

- TimeFlow does not inspect running windows or capture unsaved application state.
- It does not restore window geometry, virtual desktops, browser sessions or files.
- Snapshot JSON is user data stored with owner-only file permissions. Review it before execution; applications may interpret their arguments in application-specific ways.
- Restore exits with a non-zero status if any requested executable is missing or fails to launch.
- Only save commands and arguments you trust. TimeFlow itself never invokes a shell.
- This prototype is not a backup system and does not replace filesystem snapshots or recovery media.

## Verification

Run `python3 -m unittest discover -s tests -v`.
