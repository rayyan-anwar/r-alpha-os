# Development scripts

## Local module catalog

The module command works against a local catalog containing one directory per module, each with a module.json manifest:

```sh
python scripts/ralpha-module --catalog sdk/examples list
python scripts/ralpha-module --catalog sdk/examples plan org.ralpha.example-theme
python scripts/ralpha-module --catalog sdk/examples status
python scripts/ralpha-module --catalog sdk/examples disable org.ralpha.example-theme
python scripts/ralpha-module --catalog sdk/examples enable org.ralpha.example-theme
```

Activation preferences are stored per user in ~/.config/ralpha-os/modules.json (or under XDG_CONFIG_HOME). Use --state-file to select another file. Enabling a module also enables its dependency chain. Disabling a dependency is refused while another enabled module requires it. These commands only record preferences; they do not install, execute, start or stop modules.
\n## Profile installation\n\nProfile installs list the package set and require an interactive confirmation. For an explicitly non-interactive install, pass `--yes`, for example `sudo ralpha-profile --install developer --yes`. Review the profile package list before confirming.\n