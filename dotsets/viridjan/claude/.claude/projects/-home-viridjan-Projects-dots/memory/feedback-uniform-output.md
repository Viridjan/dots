---
name: feedback-uniform-output
description: sysup output (Results recap) must look the same whatever command ran
metadata:
  type: feedback
---

User wants sysup's end-of-run output identical in layout for every command (`--update`, `--check`, `--actions`, first run, `--yes`). Done 2026-12-07 (6dbddb0): no `phase:`/`action:` prefixes, no "not selected" rows, one `N ok · N skipped · N failed · N warnings` line always.

**Why:** different commands printed different recap shapes (internal phase rows vs step names), confusing to read.
**How to apply:** new output paths go through `print_recap`/`_record`/`warn`; don't add per-command summary formats. Related: [[feedback-sync-report]].
