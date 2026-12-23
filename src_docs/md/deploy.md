---
this_file: src_docs/md/deploy.md
---

# Deploy

Deploying means placing a package in a FontLab data folder. Instamix does the same work from three places: a terminal, FontLab's Python panel and an `install.vfpy` that FontLab opens.

## The data folder

Instamix finds `<data>` in this order:

1. `--data-dir` on the command line
1. `$FONTLAB_DATA_DIR`
1. `fontlab.flPreferences().dataPathDefault`, inside FontLab
1. `~/Library/Application Support/FontLab/FontLab 9` on macOS, `Documents\FontLab\FontLab 9` on Windows

`fontlab-instamix env` prints the folder it chose, together with the Python version, platform and site-packages path.

## From a terminal

```sh
fontlab-instamix ext install dist/com.example.countglyphs.fontlabextz
fontlab-instamix ext install examples/com.example.hello.fontlabext --copy
fontlab-instamix bootstrap path/to/project
fontlab-instamix pkg install fonttools
```

`ext install` stores a copy of the extension in `Extensions/Library/` and links each file from that copy into place, so the source folder can be deleted afterwards. `--copy` copies the files instead of linking; Windows always copies. `bootstrap` links straight to the files in your checkout, so edits there take effect after a FontLab restart. `bootstrap` installs a project from its `[tool.fontlab-install]` table and prints, for example, `installed com.example.mytools (13 paths)`.

Restart FontLab after an install. FontLab reads Scripts, plugins and site-packages at launch.

## From FontLab's Python panel

```python
import fontlab_instamix as im
im.install("path/to/com.example.countglyphs.fontlabextz")
im.install_project("path/to/project")
im.installed()
im.uninstall("com.example.countglyphs")
```

Instamix must already be in FontLab's site-packages. Open `install.vfpy` from the instamix repository once, or let a project stub fetch it.

## With `install.vfpy`

Open a project's `install.vfpy` in FontLab with File > Open. The stub installs instamix if needed, installs the project and shows a message. This is the route for users who do not use a terminal.

## What gets written

For each install instamix writes:

- the package files in FontLab's folders: Scripts, Encoding, Codepage, Actions, Data, `Extensions/<kind>/` and `python/3.11/site-packages`
- `Extensions/Library/<id>.fontlabext`, holding the manifest
- `Extensions/.instamix/<id>.json`, a ledger of every placed path, and a line in `Extensions/.instamix/install.log`
- for a project, the launchers `Scripts/Instamix/List Extensions.py` and
  `Scripts/Instamix/Uninstall <id>.py`, and a `<name>-<version>.dist-info`
  folder whose `INSTALLER` reads `fontlab-instamix`

## Uninstall

```sh
fontlab-instamix ext uninstall com.example.mytools
```

Instamix uses the ledger and reports changed copies and retargeted links it
keeps. Save edits made through extension symlinks before uninstalling.
PyPI dependencies stay installed because other packages may need them.
Remove them with `fontlab-instamix pkg uninstall NAME`.

## Update

Install the new version over the old one. If the installer names another pack
that owns a conflicting path, update that pack first. If it is already up to
date, move the listed paths to a backup folder outside the install destinations,
then rerun the installer. Preserve backups and install receipts.

Instamix restores the previous files and receipt if replacement fails.
Already installed dependencies or bundled extensions can remain after a
later failure. Check the installer output for completed and incomplete installs.
