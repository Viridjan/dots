---
name: lts-kernel
description: 2026-12-05 user chose LTS kernel default on all machines, mainline kept as fallback; Plancia nvidia + Surface lts unverified
metadata:
  type: project
---

User decided 2026-12-05: linux-cachyos-lts is the default kernel on every machine, mainline linux-cachyos kept as the 2nd boot entry (not removed). Surface: linux-surface-lts only if the linux-surface repo ships it (generic LTS lacks touch/pen patches).

**Why:** user wants the long-term kernel; rollback via boot menu.

Desktop verified on LTS 2026-12-05 (`6.18.66-2-cachyos-lts`, BOOT_ORDER `*lts` first).

**How to apply:** feature `lts-kernel` (desktop, plancia) + `_limine_lts_default` in optimize; vjsurface picks the Surface kernel. Open: Plancia NVIDIA module flavour (precompiled needs `linux-cachyos-lts-nvidia-open`), Surface: no linux-surface-lts in the repo on 2026-12-05, stays mainline linux-surface. See [[device-missing-after-kernel-upgrade]].
