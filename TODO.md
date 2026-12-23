---
this_file: TODO.md
---

# Remaining checks

On macOS and Windows, use the approved native test environment.

- [ ] Run the released installer and consumer stubs with two wheel versions. Check that the newest compatible wheel wins and conflicts preserve edited files and receipts.
- [ ] Reuse a virtual environment pointing at FontLab’s own site-packages. Check links and imports in both Python interpreters.
- [ ] Run the remote CLI against FontLab. Check setup before discovery, package installation and imports after refresh.
- [ ] Check that App and Instamix choose the right data folder and interpreter for each consumer, including CrossOver.
- [ ] Run the provider and submit a remote hook in Wine or CrossOver.
- [ ] Test PythonQt selection of several files, one folder and cancellation.
- [ ] Force a replacement failure and check restored files, permissions and receipts.
- [ ] Install Plugmix and check that App discovers generated lowercase bundles.
- [ ] On Windows, repair a virtual environment using a uv junction and check existing imports.
- [ ] On Windows, use the released stub to upgrade Instamix 1.0.12 to at least 1.0.13 before project installation.
- [ ] Check the 1.0.21 documentation in the light theme with remote assets loaded.
- [ ] After authorized publication, verify exact-commit CI, matching GitHub and PyPI artifacts, installed metadata and licence, and the live documentation and installer download.
