---
this_file: src_docs/md/reference.md
---

# Reference

Look up the commands, Python calls and manifest fields for installing and removing FontLab extensions and packages.

## Command line

Run `uvx --from fontlab-python-instamix fontlab-instamix`, or use
`fontlab-instamix` or `python -m fontlab_instamix` after installing.
Put `--data-dir DIR` before the subcommand to select a FontLab data folder.

| Command                                                            | Does                                                           |
| ------------------------------------------------------------------ | -------------------------------------------------------------- |
| `env`                                                              | print Python, platform and FontLab folders as JSON             |
| `ext install PATH… [--copy] [--run-hooks]`                         | install extension folders, root manifests or `.fontlabextz` zips |
| `ext list`                                                         | list installed extensions: id, version and name, tab-separated |
| `ext uninstall ID…`                                                | uninstall extensions by id                                     |
| `pkg install SPEC… [--upgrade]`                                    | install PyPI or `git+` packages with uv                        |
| `pkg list`                                                         | list installed distributions                                   |
| `pkg uninstall NAME…`                                              | remove packages installed with `pkg install`                   |
| `wrap SOURCE [--id ID] [--name N] [--version V] [--out DIR] [--zip]` | wrap a script or folder into a `.fontlabext`                  |
| `pack FOLDER… --out FILE`                                          | pack one or more extension folders into a `.fontlabextz`      |
| `bootstrap [PROJECT] [--copy]`                                     | install a project checkout from its `[tool.fontlab-install]`   |
| `uv fetch [--force [--version V]]`                                  | find or download uv in `<data>/python/uv`                      |
| `venv`                                                             | create `<data>/.venv` for Python 3.11                          |
| `stub FOLDER… [--force]`                                           | write the `install.vfpy` stub into repository folders          |

Instamix runs uv as a separate program. It never runs `sys.executable`, which inside FontLab is FontLab itself.

### Remote commands

Install with `uv tool install --upgrade 'fontlab-python-instamix[remote]'`, then run
`fontlab-instamix --remote env`. Use a numbered Remopy release, 2.0.13 or later.
Local build labels on those releases work too. Prereleases, development builds
and unrecognized versions are refused.
Use `--remote` with `env`, `pkg`, `ext` or `venv`. Put `--bridge PATH` before the
command to select a specific Remopy bridge. Setup follows a bundled bridge to
its FontLab app, including apps in the macOS user Applications folder.
With an external bridge wrapper, setup uses the default installation or the
user's Applications folder on macOS if the system installation is absent.
Run extension hooks inside FontLab.

Remopy opens a setup `.vfpy` in FontLab before connecting to MCP. The script
enables external MCP and turns on Hide warning dialogs. Both preferences
persist. Installation starts after Remopy confirms the script ran, the tool
catalogue responds and Instamix verifies the host data folder and shared access.
After a setup timeout, inspect the reported files before trying again.

## Python API

```python
import fontlab_instamix as im
im.install(path)           # an extension folder, root manifest or .fontlabextz zip
im.install_packages("fonttools>=4")
im.uninstall(ext_id)       # returns the paths kept because they changed
im.installed()
im.install_project(path)   # a project checkout or its install.vfpy
im.data_dir()
```

## Manifest keys (`manifest.fontlabextj`)

| Key           | Meaning                                            |
| ------------- | -------------------------------------------------- |
| `id`          | reverse-DNS id, matching the folder name           |
| `name`        | display name                                       |
| `version`     | version string                                     |
| `min_fontlab` | declared minimum (not enforced by Instamix)        |
| `description` | short description                                  |
| `python`      | `requires` (PEP 508 list) and `packages` (folders) |
| `vars`        | values for `{var}` in destinations                 |
| `install`     | list of `{"from": …, "to": …}` entries             |

## Project keys (`[tool.fontlab-install]`)

| Key            | Meaning                                                                                                               |
| -------------- | --------------------------------------------------------------------------------------------------------------------- |
| `id`           | required reverse-DNS id                                                                                               |
| `name`         | distribution name, used for the dist-info folder                                                                      |
| `packages`     | package folders for site-packages                                                                                     |
| `scripts`      | folder of Scripts menu folders                                                                                        |
| `extensions`   | folder of plugin bundles                                                                                              |
| `dependencies` | PEP 508 requirements, from PyPI or sibling checkouts                                                                  |
| `init-script`  | add the `fontlabapp.plugins` startup block to `<data>/initScript.py`; on by default only for `com.fontlab.fontlabapp` |

## Plugin bundle (`plugin.json`)

| Key               | Meaning                                              |
| ----------------- | ---------------------------------------------------- |
| `id`              | unique across kinds; matches the class `name`        |
| `name`            | title; matches the class `title`                     |
| `kind`            | `reporter`, `filter`, `tool`, `palette` or `general` |
| `version`         | three-part version                                   |
| `entry`           | `module:Class` inside the bundle                     |
| `min_app_version` | minimum fontlabapp version                           |
