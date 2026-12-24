---
this_file: PLAN.md
---

# Instamix plan

The code is covered by tests with stand-ins for FontLab. The larger remaining work
is acceptance on real systems. Native checks require the approved serialized guard
and owned fixtures. The consumer execution and owner-folder recovery holds remain
in force.

1. **Installer and project stubs on macOS and Windows.** Qualify the released
   installer (Issue 271), upgrades from old installations (Issue 259), rollback,
   shared site-packages reuse and plugin discovery by App, in an owned FontLab data
   folder. Exercise consumer stubs after the consumer execution hold is lifted.
2. **Remote use.** Qualify the script-first command line against a live FontLab on
   macOS and Windows, with a bridge that returns the tool catalogue and Remopy
   2.0.13 or later, and then Wine/CrossOver. Keep unresolved submission receipts
   and check their state before any replay.

The single checks are in [TODO.md](TODO.md).
