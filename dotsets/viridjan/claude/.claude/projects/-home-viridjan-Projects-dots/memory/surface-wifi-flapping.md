---
name: surface-wifi-flapping
description: Surface Wi-Fi drops every ~17 s on the guest AP (iwlwifi missed beacons, power save on); sysup "Could not resolve host" warnings come from this
metadata:
  type: project
---

2026-12-04 on the Surface (Intel AX211, iwlwifi) on network "GUEST-Effe.Di. srl" (2.4 GHz, -49 dBm):
626 NetworkManager disconnects in 3 h, `missed beacons exceeds threshold` then
`CTRL-EVENT-DISCONNECTED reason=4 locally_generated=1`, `Power save: on`. sysup's `_wait_online`
passed in an up window and pacman/flatpak/git then failed on DNS.

Live test: `iw dev wlan0 set power_save off`; after reboot on `vj-wifi`: power save off, 0 drops
in 22 min — guest AP not retested yet. Applied by the user by 2026-12-05 (connection shows powersave `disable`):
`nmcli connection modify "GUEST-Effe.Di. srl" 802-11-wireless.powersave 2`.

**Why:** sysup warnings "failed to synchronize all databases / Flathub / git pull" on the Surface
are the link, not the script.
**How to apply:** next such paste from the Surface → check `journalctl -b -u NetworkManager | grep -c 'completed -> disconnected'`
and `iw dev wlan0 get power_save` before touching sysup. Related: [[feedback-sysup-warning-logs]].
