# Alesis Strike MultiPad - Kit Manager

**English** · [Français](README.fr.md)

Tools for creating and editing the Alesis Strike MultiPad "user kits" on a
computer, from its USB backups:

- `.bkf`: *Save All User Kits* (`Strike/All User Kit And Sample Backup/`): user kits and samples;
- `.fac`: `Strike/BackUp/…/STRIKE_BACKUP_KIT.fac`: kits only.

The format is not documented by Alesis: it was reverse-engineered. **Keep a
copy of the original backup** before loading a file produced by these tools.

![Web editor: kit list, grid of the 9 pads and settings of the selected pad](docs/images/en/overview.png)

## Download

The desktop app is available from the [latest release](https://github.com/Mektoub/alesis-multipad-kit-manager/releases/latest):

| System | Package |
|---|---|
| Windows (x64) | installer `…-win-x64-setup.exe`, or `…-win-x64.zip` archive |
| macOS (Apple Silicon) | `…-mac-arm64.dmg` |
| Linux (Debian, Ubuntu, x64) | `…_amd64.deb` |

Windows packages: free code signing provided by SignPath.io, certificate by
SignPath Foundation (application in progress, see
[Code signing policy](#code-signing-policy)). Installation and first launch:
[Desktop app](docs/en/desktop-app.md).

## Commands

| Command | Purpose |
|---|---|
| `python3 -m strike_kits export BACKUP FOLDER [--no-wav]` | exports the kits as JSON and the user samples as WAV |
| `python3 -m strike_kits import BACKUP FOLDER -o NEW` | applies the JSON files and the new WAVs, writes a new backup |
| `./dev.sh serve BACKUP` | starts the editor in the browser on this backup (quick start) |
| `./dev.sh start [--frozen] [BACKUP]` | starts the desktop app (Electron), in development |
| `./dev.sh package` | builds the desktop app's .deb package (`sudo apt install ./desktop/dist/alesis-kit-manager_*.deb`) |
| `./dev.sh release X.Y.Z` | new release: versions updated, commit and tag `vX.Y.Z` (not pushed) |

`strike_kits` only needs Python 3. `./dev.sh serve` and `./dev.sh start`
also require Node.js: on first run, they create the `.venv` virtual
environment, install the dependencies and build the interface; after that,
they only redo what has changed.

## Example

```bash
python3 -m strike_kits export Backup001.bkf my_kits
# edit my_kits/kits/032_Empty.json, drop WAVs into my_kits/wav/
python3 -m strike_kits import Backup001.bkf my_kits -o Backup002.bkf
```

## Documentation

| Guide | Contents |
|---|---|
| [Editing a kit](docs/en/editing-a-kit.md) | from the backup on the device to reloading it, through the JSON files |
| [Adding a sample](docs/en/adding-a-sample.md) | required format, `wav/` folder, rules and limits |
| [Web editor](docs/en/web-editor.md) | installation, launch, usage, API |
| [Desktop app](docs/en/desktop-app.md) | launch, how it works, troubleshooting |
| [Export contents](docs/en/export-contents.md) | `kits/*.json`, `samples.json`, `wav/` |
| [Parameters](docs/en/parameters.md) | meaning and range of each field, and a method for identifying more |
| [Known limitations](docs/en/limitations.md) | what is not yet covered or verified |
| [Development](docs/en/development.md) | code layout, tests, reference backups |
| [Code signing policy](docs/en/code-signing.md) | signing of the Windows packages, team roles, privacy |

Binary formats:

- [docs/en/bkf-format.md](docs/en/bkf-format.md): `.bkf` container, samples, index lists and kit format;
- [docs/en/fac-format.md](docs/en/fac-format.md): `.fac` container.

Release history: [CHANGELOG.md](CHANGELOG.md).

## Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io/),
certificate by [SignPath Foundation](https://signpath.org/) (application in
progress). Team roles, what is signed and privacy policy:
[Code signing policy](docs/en/code-signing.md). The program transfers no
information to other networked systems unless requested by the user (the
update check only runs with their consent).

## License

Copyright © 2026 Mektoub.

This program is free software: you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later
version. It is distributed WITHOUT ANY WARRANTY; see [LICENSE](LICENSE).

This project is not affiliated with, endorsed by or sponsored by Alesis or inMusic.
*Alesis* and *Strike* are trademarks of their respective owners. The test backup
(`tests/ressources/Backup001.bkf`) contains only synthetic sounds; factory samples
are referenced by number, their audio stays on the device.
