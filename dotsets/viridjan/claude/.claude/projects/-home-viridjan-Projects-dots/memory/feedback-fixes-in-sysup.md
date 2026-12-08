---
name: feedback-fixes-in-sysup
description: Fixes found in reports (sysup or Codex) go into sysup itself, not into manual commands for the user
metadata:
  type: feedback
---

User 2026-12-08, on Codex's optimization report from Plancia: "all the fix should be done by sysup".
Turn a finding into an idempotent sysup step (with a test), gated by profile feature when machine-specific,
instead of handing the user `sudo ...` lines. Manual steps only when sysup can't do them (browser sign-ins,
GUI-only settings).

**Why:** machines like Plancia are reached only through sysup runs and ntfy reports.
**How to apply:** e.g. `_nvidia_setup` (chwd + niri VRAM profile) runs on every install/update with feature
nvidia. See [[feedback-report-vs-log]], [[feedback-fix-script-systematically]].
