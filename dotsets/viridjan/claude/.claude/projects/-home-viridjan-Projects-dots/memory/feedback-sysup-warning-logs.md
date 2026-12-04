---
name: feedback-sysup-warning-logs
description: pasted sysup warnings/log → diagnose, propose a script fix, ask before implementing
metadata:
  type: feedback
---

When the user pastes sysup warnings or a log: find the cause, propose a concrete fix (script change, not just "re-run"), and ask whether to implement it. Don't stop at a diagnosis or a workaround.
**Why:** user asked 2026-12-04 after network-failure warnings exposed two real sysup bugs (removal before download, conflict regex).
**How to apply:** every warning paste → cause + proposed sysup change + "implement?". Related: [[feedback-fix-script-systematically]], [[scripts-never-abort]].
