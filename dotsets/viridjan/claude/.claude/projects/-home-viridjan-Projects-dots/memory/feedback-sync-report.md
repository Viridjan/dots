---
name: feedback-sync-report
description: /sync report: don't mention skipped steps (init not run, README unchanged)
metadata:
  type: feedback
---

When reporting a /sync, don't say that `init` wasn't run or which steps were skipped; report only what changed and the push result.

**Why:** user said "don't need to tell me you didn't run init" (2026-11-29).

**How to apply:** /sync summary = edits made, memories saved, commit hash, push ok. Related: [[push-after-changes]].
