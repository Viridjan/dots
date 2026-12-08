---
name: profile-names-lists
description: 2026-12-08 decisions: desktop profile = vj_desktop (hostname vj-desktop); Plancia no GitHub/Claude logins; base system in [paru].keep, replaced apps in [paru].drop
metadata:
  type: project
---

- Profile `desktop` renamed `vj_desktop` (user); hostname set to `vj-desktop` by sysup (`set_hostname`;
  "_" invalid in hostnames). `PROFILE_RENAMES` migrates local configs; `dotsets/viridjan/desktop` is a
  temporary symlink — delete once the desktop ran `--actions stow-symlinks,services` (TODO.md).
- Plancia: never logged in to GitHub or Claude (user) → feature `no-dev-logins`; don't suggest gh/ssh/claude
  logins there. Secure Boot stays off (user) → feature `no-secure-boot`; never suggest enabling it.
- Unlisted packages are sorted into shared lists, not local ignores: installer base system → `[paru].keep`,
  apps replaced by one-app-per-scope → `[paru].drop` (uninstalled when unneeded). The Surface's local
  [ignored] was emptied 2026-12-08.

**Why:** user asked to put every unlisted app "in all lists where needed" and to automate the rename.
**How to apply:** new unlisted package in a report → classify into keep/drop/install, not ignore. See
[[feedback-one-app-per-scope]], [[plancia-first-run]].
