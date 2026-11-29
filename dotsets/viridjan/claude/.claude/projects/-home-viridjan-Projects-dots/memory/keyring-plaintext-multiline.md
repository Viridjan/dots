---
name: keyring-plaintext-multiline
description: No autologin, no blank keyring (user decision 2026-11-29); blank login.keyring broke on multi-line secrets in gnome-keyring 51.1
metadata:
  type: feedback
---

Decision 2026-11-29: autologin OFF, login keyring has the login password (pam_gnome_keyring unlocks it at the greeter). The user rejected the blank-keyring workaround after it broke.

What broke: gnome-keyring 1:51.1 saves a blank-password keyring as plaintext GKeyFile but writes multi-line secrets (Proton SSO certificate) raw. Next daemon start: `keyring was in an invalid or unrecognized format: …/login.keyring`, Login collection missing, gh "token invalid", Brave created a new "Brave Safe Storage" in a fresh `Default_Keyring` (deleted afterwards; data Brave encrypted with it, ~12:50–13:00, lost). Repair that worked: that `secret=` + continuation lines (up to `mtime=`) → `binary-secret=<UPPER hex of the utf-8 value>`, restart gnome-keyring-daemon. Any later rewrite of the plaintext file breaks it again. Broken copy: `~/.local/share/keyrings/login.keyring.broken-20261129` (plaintext secrets; delete when no longer needed).

**Why:** blank keyring = unencrypted secrets + file corruption; autologin + encrypted keyring = prompt every login.

**How to apply:** don't propose autologin or a blank keyring again. Before deleting a keyring collection, list its items (Brave/Chromium Safe Storage keys matter).
