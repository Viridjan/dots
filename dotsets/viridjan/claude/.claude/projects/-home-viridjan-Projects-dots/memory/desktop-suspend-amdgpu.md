---
name: desktop-suspend-amdgpu
description: Desktop suspend broken (RX 6700 XT SMU resume bug); user DROPPED it 2026-11-29 — shuts down instead, don't raise it
metadata:
  type: project
---

Desktop (RX 6700 XT, MP1 11.0.11): every suspend → `RunDcBtc failed!` / `resume of IP block <smu> failed -62`, black screen or power-off. Cause: unmerged AMD patch "drm/amd/pm: Fix SMU messages after system resume for smu 11.0.x". Reported as https://github.com/CachyOS/linux-cachyos/issues/1179. BIOS 17.03 → 20.01 flashed 2026-11-29 (XMP 2400 on); not retested.

**Why:** 2026-11-29 the user said to stop: they power the PC off instead of suspending and prefer it. TODO section removed.

**How to apply:** don't propose suspend tests, kernel patches or follow-ups on #1179 unless the user brings suspend up again.
