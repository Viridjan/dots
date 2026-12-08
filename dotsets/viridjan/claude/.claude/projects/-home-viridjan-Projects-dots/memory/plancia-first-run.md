---
name: plancia-first-run
description: 2026-12-08 Plancia fresh-install bring-up: what broke and what sysup now does itself; Plancia boots into niri
metadata:
  type: project
---

Plancia (CachyOS, RTX 4070 SUPER) booted to greetd's stock agreety text login. Fixed in sysup 2026-12-08:
keyserver outage no longer aborts keyrings; `_ensure_graphical_login` (greetd = display-manager,
graphical.target, dms-greeter, niri preselected in `/var/cache/dms-greeter/.local/state/memory.json`);
`dms.service` in `[systemd].user` (niri came up empty without it); stow repo-wins + refold; libs via
`$SYSUP_LIB`; backup/rebase work without a git identity; self-update rebases diverged clones; only `dots`
cloned without feature `all-repos`; Hyprland/Sway in `[paru].drop`. Plancia works in niri as of that evening.

**Why:** a fresh machine must come up with one sysup run; each of these stopped it.
**How to apply:** for other-machine trouble read the ntfy report first ([[feedback-report-vs-log]]). Plancia's
agreety shell lacks ~/.local/bin on PATH — use `$HOME/Projects/dots/scripts/.local/bin/sysup`. Unlisted apps from the CachyOS install: `sysup --actions prune-unlisted` (2026-12-08; not yet run there). Unresolved:
`sudo: timed out reading password` mid-upgrade (cause unknown). See [[feedback-stow-repo-wins]].

State 2026-12-08 23:11: Plancia audit clean (0 failed, 0 warnings). Plancia keeps Codex, drops Vesktop
(profile `[paru].drop`), has `gtk-3.0@plancia` (bookmark Scaricati). Its local repo edits arrive via the
`--check` report diff; turn them into commits here.
