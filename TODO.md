---
this_file: TODO.md
---

# Remaining checks

On macOS and Windows, use the approved native test environment.

- [ ] Run the released installer and consumer stubs with two wheel versions: the newest compatible wheel wins, and conflicts preserve edited files and receipts.
- [ ] Reuse a virtual environment pointing at FontLab's own site-packages; check links and imports in both Python interpreters.
- [ ] Run the remote CLI against FontLab: setup before discovery, package installation and imports after refresh.
- [ ] Check that App and Instamix choose the right data folder and interpreter for each consumer, including CrossOver.
- [ ] Run the provider and submit a remote hook in Wine or CrossOver.
- [ ] Test PythonQt selection of several files, one folder and cancellation.
- [ ] Force a replacement failure and check restored files, permissions and receipts.
- [ ] Install Plugmix and check that App discovers the generated lowercase bundles.
- [ ] On Windows, repair a virtual environment that uses a uv junction and check existing imports.
- [ ] On Windows, use the released stub to upgrade Instamix 1.0.12 to at least 1.0.21 before project installation.
- [ ] Check the documentation site in the light theme with remote assets loaded.
- [ ] Verify 1.0.21: matching GitHub and PyPI artifacts, installed metadata and licence, and the live documentation and installer download.
