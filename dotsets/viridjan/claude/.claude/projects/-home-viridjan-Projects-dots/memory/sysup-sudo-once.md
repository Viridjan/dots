---
name: sysup-sudo-once
description: sysup asks one password per run (run-only NOPASSWD drop-in) — user choice 2026-11-27
metadata:
  type: project
---

sudo tickets are per tty and `_paru` runs paru in a `script` pty, so each paru call re-prompted. User chose a **run-only** grant: after the password, `/etc/sudoers.d/zz-sysup-run` (`NOPASSWD: ALL`) until `_cleanup`, 6h `systemd-run` expiry. The file also sets `Defaults:<user> verifypw=any`: paru `SudoLoop` (user paru.conf) runs `sudo -v`, and default `verifypw=all` asked again because `%wheel` has no NOPASSWD (2026-12-02). Rejected: permanent `timestamp_type=global`, dropping the pty (progress bars). `timestamp_type=global` as a run drop-in fails: applies only from the next auth (second password).
Fingerprint skip (sudo-nofinger + askpass, 2026-11-27) and a pam_fprintd strip (2026-12-02) were both removed 2026-12-02 at user request: sysup has no fingerprint conditions; don't re-add.
**Why:** user wants one prompt without weakening sudo outside runs.
**How to apply:** don't propose global sudo changes for this; new root steps inside a pty are covered only while the grant exists. Related: [[security-stack]].
