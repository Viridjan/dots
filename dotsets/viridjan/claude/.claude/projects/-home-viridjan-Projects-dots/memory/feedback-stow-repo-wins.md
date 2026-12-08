---
name: feedback-stow-repo-wins
description: Stow conflicts: the repo copy always wins; live files are moved to stow-replaced backups automatically
metadata:
  type: feedback
---

User 2026-12-08: "stow conflicts should be always overwritten by the repo". `_stow_repo_wins` moves the live
file to `~/.local/state/dots/stow-replaced-<time>/<pkg>/` and restows; `--adopt` stays the explicit opposite.

**Why:** fresh machines (Plancia) had real configs in the way and every run failed with stow conflicts.
**How to apply:** never propose "live wins" as the default; for live edits worth keeping (e.g. Claude memory on a
folded ~/.claude), copy them into the repo before a deploy. Related: Plancia clones only `dots` (feature
`all-repos` on desktop + surface clones every projects.toml repo). See [[feedback-shared-vs-per-device]].
