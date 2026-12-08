---
name: feedback-report-vs-log
description: "report" = the sysup failure report on ntfy (read it there); "log" = the local ~/.local/state/dots/sysup.log
metadata:
  type: feedback
---

When the user says "report" (or "check the last report"), read the sysup failure report from the ntfy topic
(`[report] ntfy` in packages.toml: `curl "$URL/json?poll=1&since=12h"`, the attachment URL holds the text).
"Log" means the local file on this machine (`~/.local/state/dots/sysup.log`, `.1`…).

**Why:** user, 2026-12-08: reports come from other machines (Plancia) that I can't reach; logs are local.
**How to apply:** don't ask the user to paste output when a report exists; fetch it. Don't print the topic URL
(public topic). See [[failure-reports-kde]], [[feedback-sysup-warning-logs]].

Repo changes on machines that can't push (Plancia): `sysup --check` puts them in the report's
`== Local repo changes` section; the user wants them read and turned into commits here (usually
`<pkg>@<profile>`), pushed from this machine (2026-12-08).
