---
name: arctis-usb-71
description: Headphones missing from audio = Arctis Nova Pro Wireless base station failed USB enumeration (error -71); fix is port/cable, not software
metadata:
  type: project
---

Desktop headphones: SteelSeries Arctis Nova Pro Wireless, USB base station `1038:12e0`. 2026-11-29 they vanished from audio settings: kernel `usb 1-4: device not accepting address N, error -71` / `unable to enumerate USB device` (also the boot before). Replugging into the same port failed again; moving port/cable fixed it.

**How to apply:** "headphones not in audio settings" → `lsusb | grep 1038` + `journalctl -k | grep 'usb 1-'`. -71 = line/port problem: other rear port, other cable, base station's other USB-C input. A `wpctl status` "Audio/Source alsa_input.usb-SteelSeries…" line under Settings is only the remembered default, not proof the device is present.
