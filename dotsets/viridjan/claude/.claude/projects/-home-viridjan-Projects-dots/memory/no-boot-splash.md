---
name: no-boot-splash
description: 2026-12-07 user chose no Plymouth splash on every machine (sysup optimize drops `splash`); the "three dots on grey" boot screen
metadata:
  type: project
---

User 2026-12-07: the grey screen with three dots before login = CachyOS Plymouth splash (shown ~10 s, up to 33 s when tmpfiles-setup-dev-early/ldconfig were slow). User chose "Remove the splash" over speeding up boot. `_no_boot_splash` in `sysup --actions optimize` removes `splash` from /etc/default/limine KERNEL_CMDLINE or /etc/default/grub GRUB_CMDLINE_LINUX*, then limine-update/grub-mkconfig; stamp `no-splash` after the rebuild.

**Why:** user found the splash confusing/slow-looking; wants fixes in the script, not only live.

**How to apply:** don't re-add `splash`. Slow boot itself (limine loader 12.8 s, tmpfiles-dev-early 11.5 s on 2026-12-07) was not investigated — offer it if the user complains about boot time. User claimed it was "fixed already" before; no record found in git/memory/transcripts.
