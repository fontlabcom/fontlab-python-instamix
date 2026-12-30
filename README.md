---
this_file: README.md
---

# fontlab-python-instamix

Use Instamix to install and update scripts, plugins and Python packages in
FontLab 9.1 or later. Run it in FontLab’s Python panel or from a terminal.

Documentation: <https://code.fontlab.com/fontlab-python-instamix/>

- **Extensions**: `.fontlabext` folders (also selectable by their root
  `manifest.fontlabextj`) and `.fontlabextz` zips are copied to
  `<data>/Extensions/Library/<id>.fontlabext`, then their files are linked
  into `Scripts`, `Encoding`, `Codepage`, `Actions`, `Data`, `Extensions` and
  `python/3.11/site-packages`. Uninstall uses the ledger and keeps tracked
  copies with changed contents and links with changed targets.
- **Packages**: PyPI and `git+` packages go into FontLab's site-packages
  through [uv](https://docs.astral.sh/uv/), run as its own binary (never
  through `sys.executable`, which is FontLab itself on Windows).
- **Projects**: a repository with `[tool.fontlab-install]` in its
  `pyproject.toml` installs itself with a generated `install.vfpy`.

`<data>` is FontLab's data folder: `--data-dir`, else `$FONTLAB_DATA_DIR`,
else `fontlab.flPreferences().dataPathDefault`, else
`~/Library/Application Support/FontLab/FontLab 9` (macOS) or
`Documents\FontLab\FontLab 9` (Windows).

## Install inside FontLab

[Download the single install.vfpy](https://code.fontlab.com/fontlab-python-instamix/install.vfpy)
and open it in FontLab 9.1 or later (File > Open). It verifies the PyPI
wheel's SHA-256 and installs its distribution metadata and licence.
For offline use, put a wheel in the adjacent `dist/` or in
`../fontlab-python-instamix/dist/`. The installer deduplicates wheel paths
and selects the newest eligible version, with a minimum of 1.0.21 final.
If all local wheels are too old, build a newer wheel or move them out of
`dist/`. If wheels for the same selected version differ, keep only the
intended build. The installer preserves the previous package and metadata
on download or validation failure and restores them on replacement failure.

The standalone installer and project stubs require FontLab or an explicit
`FONTLAB_DATA_DIR`, including when Instamix is already installed. Importing with
the `install_vfpy_import` sentinel has no installation side effects. CLI and
direct API data-folder defaults remain as described above.

The installer uses the running FontLab Python version (3.11 outside the host).
The repository's own `install.vfpy` can copy its adjacent source tree without
distribution metadata when its `dist/` has no wheel. Build a wheel for a
sibling checkout. For an editable install use `fontlab-instamix bootstrap DIR`
with Instamix already installed.
Then in FontLab's Python panel:

```python
import fontlab_instamix as im
im.install("path/to/com.example.hello.fontlabextz")
im.install_packages("fonttools>=4")  # distribution requirements for scripts
im.installed()  # installation records
im.uninstall("com.example.hello")
```

These calls use the data folder resolved above. Pass `data=Path("scratch-fontlab").resolve()`
to any of them to use an explicit folder (import `Path` from `pathlib`).

## Existing installation conflicts

Install order matters when a script moves from one pack to another. Update the
pack that had the script first, then install the pack that has it now. For
example, update FontLab Python Scriptmix before you install FontLab Python
Examples. When a conflicting path still matches another pack's receipt,
Instamix leaves the path in place and names that pack. If that pack is
already up to date, move the listed paths to a backup folder outside Scripts,
then rerun the installer.

A receipt for a symlink does not authorize replacing a real directory now found
there. Instamix reports these conflicts before changing a tracked project's files
or installing its sibling dependencies; changed and unrecorded content is kept.
Move each reported conflict to a separate backup outside the install destinations,
rerun the installer, then compare and recover your files. Do not delete conflicts
or remove ownership receipts to force an overwrite.

If a later dependency or bundled extension fails, the exception's
`installed_records` lists the changes already committed. The CLI and regenerated
installer stubs print these results and the failure; missing requirements are
labelled incomplete. Direct API calls still raise and the CLI exits nonzero.
On a first install, dependencies can be committed before an unrecorded conflict
in the requested project is discovered. No automatic backup or adoption occurs.

## Legacy project upgrades

Use the current shared installer before upgrading an old `install.vfpy`
installation. Instamix 1.0.8 can remove other legacy-installed files after an
unowned target blocks the replacement. The corrected bootstrap refuses that
provider and obtains a replacement before deployment; if replacement fails,
it keeps the previous provider and stops.

The corrected project installer restores affected legacy files and receipts
when replacement fails. If restoration itself fails, its error gives the
retained recovery folder. Dependency installation has its own external effects;
this guarantee concerns the project's deployed files and ownership records.

## Shared Python packages

`install_packages(*specs, data=None)` installs distribution requirements, then
refreshes import caches. It does not infer distribution names from import names
or reload modules already imported. `im.install` continues to install extensions.

Package installation creates or verifies `<data>/.venv`, using the embedded
Python version and architecture inside FontLab. Terminal commands without
`--remote` default to FontLab 9's Python 3.11 and the current OS and architecture.
A qualified uv Python request prevents accidental Intel
selection on Apple Silicon. uv is kept in `<data>/python/uv/`.

New venvs read `<data>/python/<version>/site-packages` through a managed
`.pth` file. An existing compatible venv whose site-packages resolves to that
exact canonical directory is reused without adding or changing files. Packages install directly into that canonical directory, which
FontLab already adds to its import path. FontLab need not process `.pth` files.
Instamix refuses unrelated `.pth` files and incompatible venvs. Inside FontLab
on Windows it can retarget an existing venv whose Python home uses a uv
minor-version junction.

Remote callers can pass `env.Target(version, platform, arch)` to
`packages.install`, `packages.listed`, `packages.uninstall` and `venv.create`.
These provider APIs do not themselves contact FontLab.

## Command line

```sh
uvx --from fontlab-python-instamix fontlab-instamix --help
fontlab-instamix env                       # Python, platform, FontLab folders
fontlab-instamix ext install Hello.fontlabextz com.example.other.fontlabext --copy
fontlab-instamix ext list
fontlab-instamix ext uninstall com.example.hello
fontlab-instamix pkg install fonttools "git+https://github.com/o/r"
fontlab-instamix pkg list
fontlab-instamix pkg uninstall fonttools
fontlab-instamix wrap MyScript.py --id com.me.myscript --zip
fontlab-instamix bootstrap path/to/project
fontlab-instamix uv fetch                  # find uv or download it to <data>/python/uv
fontlab-instamix venv                      # <data>/.venv for Python 3.11
```

After installing, use `fontlab-instamix` or `python -m fontlab_instamix`
with Python 3.11 or later. Put `--data-dir "$PWD/scratch-fontlab"` before
the subcommand to try an install in a scratch folder. `wrap`, `pack` and
`stub` use their own input and output paths.

## Extension format

A `com.example.hello.fontlabext` folder (reverse-DNS name) holds
`manifest.fontlabextj` at its root:

```json
{"id": "com.example.hello", "name": "Hello", "version": "1.0.0",
 "min_fontlab": "9.1",
 "python": {"requires": ["fonttools>=4"], "packages": ["src/hello"]},
 "vars": {"family": "Example Sans"},
 "install": [{"from": "scripts", "to": "Scripts/{}"},
             {"from": "encoding/*.enc", "to": "Encoding/{}"},
             {"from": "data", "to": "Data/{family}/"}]}
```

Destinations start with a target (`Scripts`, `Actions`, `Codepage`, `Data`,
`Encoding`, `Extensions`, `site-packages`, any case). Under `Extensions`,
use a subfolder other than `Library` or `.instamix`. `.` is the target root, `{}` the
extension name without `.fontlabext`, `{var}` a value from `vars`. Unknown
variables, unknown targets and `..` are errors. Files are linked one by one
(copied on Windows or when a symlink fails). A `.fontlabextz` is a zip holding
one or more `.fontlabext` folders; absolute, drive-letter and `..` members are
refused. Zip hooks (`install.vfpy` or `install_<folder>.vfpy` beside the
extension folder) run only with `--run-hooks`. Instamix reads `min_fontlab`
as metadata. Unknown manifest keys are errors, except `this_file`.

See `examples/com.example.hello.fontlabext`.

## Plugin drafts and selection helpers

`fontlab-instamix wrap demo.py --kind reporter --plugin-id Demo --name Demo --entry demo:Demo --min-app-version 1.2.31` packages an existing App-compatible draft.
`gui.install_selected()` selects multiple archives/manifests; `folder=True`
chooses one extension directory. See [examples and API](examples/plugins.md).

## Stub install.vfpy for other projects

`fontlab-instamix stub DIR` writes `install.vfpy` (`--force` replaces an
existing file). In a checkout with `pyproject.toml`, the bootstrap uses an installed
Instamix release of at least 1.0.21 with both migration and destination checks.
It also accepts linked checkouts and local-version builds with the required API. If it needs a
replacement, it uses the standalone wheel installer. A failed replacement
restores the previous package, metadata and imports.
It then calls `bootstrap.install_project(__file__)`. The canonical resource is
`src/fontlab_instamix/stub_install.vfpy`; generated copies are checked for parity.

For a `.fontlabext` folder, `stub DIR` writes a two-line entry that calls
`extension.install` on that folder. This short entry requires Instamix installed;
use the standalone installer once first. To distribute multiple extensions:

```sh
fontlab-instamix pack com.example.first.fontlabext com.example.second.fontlabext --out tools.fontlabextz
```

Every manifest and root identity is checked before creating a temporary archive;
case-insensitive duplicate identities are refused. A failed pack preserves the
previous output archive. Install/uninstall still tracks each extension separately.

`install_project` reads `[tool.fontlab-install]`:

```toml
[tool.fontlab-install]
id = "com.example.tool"           # required, reverse-DNS
name = "Tool"
packages = ["src/tool"]           # default: [tool.hatch.build.targets.wheel] packages
scripts = ["tools/Extra"]         # top-level Scripts/ is always included
extensions = "Extensions"         # .fontlabext folders and <kind>/<Name>.fontlab<kind> bundles
dependencies = ["fontlab-fly>=1"] # default: [project] dependencies
init-script = false               # default: true only for com.fontlab.fontlabapp
```

It matches the legacy `install.vfpy`:

- Top-level `Scripts/` maps onto FontLab's `Scripts/`; other listed folders map to `Scripts/<path>`. `__pycache__`, `*.pyc`, `*.vfpyc` and `.DS_Store` are skipped.
- Plugin bundles with `plugin.json` go to `Extensions/<kind>/<Name>.fontlab<kind>`.
  Bundled `.fontlabext` folders get separate install records.
- Dependency markers are evaluated for FontLab's Python 3.11 on the host OS. Specs that do not apply are skipped; `METADATA` keeps all of them.
- The version comes from the static `[project].version` first. For dynamic
  versions, Git checkouts try `git describe` before the hatch-vcs version
  file and `PKG-INFO`. Other sources try those files first. The fallback
  version applies when none is available.
- `<dist>-<version>.dist-info` (INSTALLER `fontlab-instamix`) is written so `importlib.metadata` finds the package. Uninstall removes it and never follows the editable package link.
- `Scripts/Instamix/` holds `List Extensions.py` and `Uninstall <id>.py`.
- For fontlabapp, the `fontlabapp.plugins` block is added to `initScript.py`, and removed again on uninstall; `initScript.py` is deleted if nothing else is in it. Empty folders under `Scripts/` that instamix created are pruned too (never `Scripts/` itself, never a folder that existed before install).
- Dependencies uv installed from PyPI (for example fonttools) stay after uninstall: other extensions may share them, and the legacy installer also kept them. Sibling checkouts are detected only if their pyproject has a `[tool.fontlab-install]` table with a valid `id`; anything else (such as TypeRig) goes to uv.
- Case-sensitive plugin suffix upgrades refuse before writes when a distinct
  title-case bundle contains modified or unowned files, preserving its receipt.
  Unchanged managed bundles migrate normally; filesystem aliases remain supported.
- A legacy `install.vfpy` install of the same id is migrated first. Files it logged are removed; changed files are kept. If a kept file would collide with the new install, the install stops before it changes anything. Shared legacy tools (`fontlab_install.py`, `Scripts/Extensions/`) are removed once no legacy install remains.

## Development

```sh
./test.sh        # requires uv and preinstalled matching CPython 3.11 for offline venv test
./build.py --dev  # development wheel, sdist and install.vfpy in dist/
```

For a release build, `./build.py` requires a clean tracked tree and a
`vX.Y.Z` tag at HEAD.
Run `./release.py` from the branch you intend to release. It commits pending changes,
untracked files included, tags the next version, builds it and pushes the branch and the
tag. Every pushed `vX.Y.Z` tag starts `.github/workflows/release.yml`, which builds from
the tag, attaches the files to the GitHub release and uploads the wheel and the source
archive to PyPI through Trusted Publishing. `./publish.py` does the same, then waits for
the workflow and checks PyPI; it needs an authenticated GitHub CLI.

The documentation site uses fly-january 0.4.0 or later (remote theme assets) with the FontLab menu and footer.
To rebuild `docs/` and check the generated site:

```sh
uv venv --python 3.13 .docs-venv
. .docs-venv/bin/activate
uv pip install --require-hashes -r src_docs/requirements.txt
sh src_docs/build.sh
python -m unittest discover -s tests_docs -v
```

Apache-2.0. `platformdirs.py` vendors part of platformdirs (MIT, notice kept).

## Target FontLab from a terminal

Install the remote extra in the external CLI environment:

```sh
uv tool install --upgrade 'fontlab-python-instamix[remote]'
```

The extra requires a numbered Remopy release, 2.0.13 or later. Local build labels
on those releases work too. Use a numbered release if the CLI rejects a
prerelease, development or unrecognized version. Run `fontlab-instamix --remote env`,
`--remote pkg install uharfbuzz`,
`--remote pkg list`, `--remote pkg uninstall NAME`, `--remote ext install PATH`,
`--remote ext list`, `--remote ext uninstall ID`, or `--remote venv`.
`--remote --bridge path/to/executable` selects one Remopy bridge executable.
For a bundled bridge, setup opens its FontLab app. With an external bridge
wrapper, setup uses the default installation or the user's Applications folder
on macOS if the system installation is absent.
Remopy opens a setup `.vfpy` in FontLab before the first MCP connection. The
script enables external MCP and turns on Hide warning dialogs. Both preferences
persist. Instamix waits for Remopy to confirm the script ran and the bridge can
read FontLab's tool catalogue before starting the requested command. If readiness
fails, inspect the reported setup files before trying again.

The host supplies its Python version, architecture and data folder. A conflicting
`--data-dir` is refused; `FONTLAB_DATA_DIR` does not override the discovered host.

Each filesystem operation proves shared access with an owned temporary nonce file.
Long uv operations run externally in the qualified target interpreter, outside
FontLab's short remote deadline. Terminal and host architectures may differ;
the provider verifies the actual standalone interpreter. Same OS is required.
A timeout is never retried automatically and may leave partial installation data.
Cache-refresh failure reports completed installation separately; already imported
modules may need a later owner restart. The command does not restart FontLab.
Remote `--run-hooks` is refused because hooks need FontLab's execution context.
Windows/CrossOver routing and live native acceptance remain separate pending work.
