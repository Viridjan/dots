---
name: feedback-sync-report
description: Reports list only what changed; never mention skipped steps or unchanged things (README unchanged, init not run)
metadata:
  type: feedback
---

In every report (/sync and otherwise), say only what changed and the outcome (commit, push). Don't mention skipped steps (`init` not run) or things left unchanged (README, files not touched).

**Why:** user, 2026-11-29: "don't need to tell me you didn't run init" and "don't need to comunicate things that do not change".

**How to apply:** /sync summary = edits made, memories saved, commit hash, push ok. Applies to all task summaries too. Related: [[push-after-changes]].
