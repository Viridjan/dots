---
name: failure-reports-kde
description: 2026-12-06 sysup failure reports go to a public ntfy.sh topic (no auth) received by the desktop listener; KDE = optional feature next to niri, untested
metadata:
  type: project
---

User 2026-12-06: failed sysup runs must report online without any authentication (sudo ok, no email/password) so the user can check other machines' failures from the desktop. Chosen: ntfy.sh topic stored in the public repo (`packages.toml` `[report] ntfy`), reports redacted (home, user, secrets.sh patterns), desktop user service `sysup-reports` saves them to ~/.local/state/dots/reports + notify-send. KDE support = "side-by-side": `sysup --feature kde on` installs `[feature.kde]` (plasma-meta) next to niri; not tested on a real machine, README asks for GitHub issues.

**Why:** user can't see failures on Surface/Plancia/friends' machines when away from them.

**How to apply:** a pasted or received report → `~/.local/state/dots/reports/*.txt` on the desktop first. KDE problems will come as issues; plasma-meta pulls plasma-login-manager (not enabled; greetd stays). See [[feedback-sysup-warning-logs]], [[feedback-shared-vs-per-device]].
