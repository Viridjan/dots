---
name: feedback-unlisted-apps
description: Unlisted apps end up removed; picker starts unmarked, unmarked stay unlisted; --plan shows only installed removals
metadata:
  type: feedback
---

Every installed app no list names is meant to be removed eventually (user, 2026-12-09: "they will be removed anyways eventually"). The prune-unlisted picker (end of interactive `--update`) therefore starts with nothing marked, and unmarked apps are NOT sent to `[ignored]`: they stay unlisted and come back next time. Ignoring is explicit only (`sysup --pkg ignore`, post-run fix).

`sysup --plan` removal tables ("To uninstall now") list only apps installed now; the full `[paru].remove`/`drop`/`[flatpak].remove` blocklist confused the user ("I don't understand what's inside removed").

**Why:** user wants the lists to be the whole truth for the machine, and the plan view to show what would actually happen.
**How to apply:** don't add auto-ignore or pre-marking to unlisted flows; plan/preview output shows effects on this PC, not raw config. See [[profile-names-lists]].
