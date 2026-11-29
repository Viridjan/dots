---
name: keyring-plaintext-multiline
description: Blank-password (plaintext) login.keyring breaks on multi-line secrets in gnome-keyring 51.1; fix with binary-secret hex
metadata:
  type: project
---

gnome-keyring 1:51.1 saves a blank-password keyring as plaintext GKeyFile but writes multi-line secrets raw (Proton SSO certificate). On the next daemon start: `keyring was in an invalid or unrecognized format: …/login.keyring`, Login collection missing, gh says "token invalid", new secrets go to a fresh `Default_Keyring`.

Fixed on the desktop 2026-11-29: replaced that `secret=` + continuation lines (up to `mtime=`) with `binary-secret=<UPPER hex of the utf-8 value>`, `systemctl --user restart gnome-keyring-daemon`. Broken copy kept at `~/.local/share/keyrings/login.keyring.broken-20261129` (plaintext secrets). `default` file now names `Default_Keyring` (holds the new gh token).

**Why:** the blank-keyring step ([[desktop-suspend-amdgpu]] session, TODO "Autologin") will hit Surface/Plancia too.

**How to apply:** after blanking any keyring, reboot and grep the daemon journal for `invalid`; "gh token invalid" after a reboot → check this first.
