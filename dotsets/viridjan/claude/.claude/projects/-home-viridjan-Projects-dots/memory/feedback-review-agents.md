---
name: feedback-review-agents
description: whole-script reviews → parallel cheaper (sonnet) reviewer agents per slice, verify findings, fix, re-review the fix diff; agents must never reach the real desktop
metadata:
  type: feedback
---

User 2026-12-06 asked for a recursive bug/optimization review "using skills for efficiency, agents (possibly cheaper ones) for multiple tasks". Worked: 4 sonnet reviewers on sysup line slices + 1 on sysup.py/helpers, read-only; I verified each claim against code before fixing; one sonnet fixer for non-sysup files in parallel (sysup edits stay with me: one file, temp copy + mv); then a sonnet reviewer on the fix diff (found a real bug in my fix). Stop when a round only touches trivial, tested lines.

**Why:** cheaper and parallel; round 2 catches regressions the fixes introduce.

**How to apply:** tell agents not to edit files the others own, no sudo, and to mock `notify-send`/`xdg-open`/`niri` in any test — a fixer's sysup-reports test popped a real notification and opened a file on the user's screen. Findings that are design trade-offs (root-stowed /etc links, public ntfy topic, wifi root python) go to the user, not auto-fixed. See [[feedback-fix-script-systematically]], [[feedback-verification-rigor]].
