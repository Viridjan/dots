# TODO

- [ ] Plancia: Dux Calendar is the calendar (2026-11-10). After `sysup --actions install,stow-symlinks,services`:
      `dcal account add google` (browser sign-in), confirm `dcal account list` shows `ok`. Confirm `xdg-mime query default text/calendar` = `dev.duxlabs.calendar.desktop`.
- [ ] LTS kernel (2026-12-05; desktop done). Plancia: first `pacman -Qq | grep nvidia` (precompiled `linux-cachyos-nvidia-open` needs a
      `linux-cachyos-lts-nvidia-open` twin in profiles/plancia.toml; `nvidia-open-dkms` needs only headers),
      then `sysup --update`, `sysup --actions optimize`, `sudo chwd -a -f`, reboot, `uname -r` + `nvidia-smi`.
- [ ] Desktop: SuiteCRM removed from the repo (2026-12-08). If it ran there (its data is lost with the volumes):
      `bash -c 'docker compose -p suitecrm down --rmi all; docker volume ls -q --filter label=com.docker.compose.project=suitecrm | xargs -r docker volume rm'`.
- [ ] Desktop: GPU (RX 6700 XT, behind riser) links at PCIe 4.0 x8, not x16 (2026-11-29). BIOS PCIE1 back to x16
      (root port `max_link_width` = 16), card still trains x8. Power off, unplug, reseat both riser ends; if still 8,
      test the card straight in the slot (16 there = riser fault). Check:
      `cat /sys/bus/pci/devices/0000:00:01.0/current_link_width`. x8 costs ~1-2%, fine to leave.

## Plancia, once each

- [ ] Boots to a text console (2026-12-08): `sysup --actions install,services`, reboot → DMS greeter with the niri
      session (`_ensure_graphical_login`: greetd as display manager, graphical.target, dms-greeter).
- [ ] sysup rename (2026-11-08): `~/Projects/dots/scripts/.local/bin/sysup --actions stow-symlinks,services`
      (by full path: the old `vjupdate`/`vj` links point at deleted files). Confirm: `sysup --status` shows
      profile `plancia`; `systemctl --user list-timers | grep sysup-check`.
- [ ] `pacman -Q python-textual` — no longer listed; remove with `sudo pacman -Rns python-textual` if nothing else needs it.
- [ ] Italian spell check: `sysup --actions install` (hunspell-it/en_gb/en_us); Joplin: add `"it"` to
      `spellChecker.languages` in `~/.config/joplin-desktop/settings.json` (Joplin closed; create the file if missing);
      Whatsie: append `[spellcheck]` / `enabled=true` / `languages=en_GB, it_IT` to
      `~/.config/org.keshavnrj.ubuntu/WhatSie.conf` (Whatsie closed); Telegram: Settings → Advanced →
      Spell checker → Manage dictionaries → Italiano.
- [ ] `sysup --actions install`: swaps `dsearch-bin` for `dux-search-bin`; next `--update` generates `it_IT.UTF-8` if missing.
- [ ] `sysup --actions stow-symlinks,dms-import`, then log out/in: `launcher-ws` binds + watcher.
      Ctrl+N in Brave opens a focused window; PiP opens floating.
- [ ] Security (2026-11-24): `sysup --actions install,services,optimize,stow-symlinks` (arch-audit,
      lynis, ClamAV + freshclam timer, /etc hardening), then `sysup --actions lynis` once.
      OpenSnitch removed 2026-12-02; if present: `sudo rm -rf /etc/opensnitchd`.
- [ ] If present: Open Notebook (`cd ~/Projects/open_notebook && docker compose down --rmi all; cd ~ && sudo rm -rf ~/Projects/open_notebook`),
      Craft Anything (`flatpak uninstall ai.storyteller.craft-anything`).

No Flatpak: `alacritty` (terminal sandboxing issues), `shelly`.

## CachyOS 2026-11 release (2026-11-27) — desktop and Plancia

- [ ] `sysup --update`, then `sudo chwd -a -f` (cachyos-drm-awaiter replaces early KMS; NVIDIA profiles drop the
      `kms` mkinitcpio hook, Intel/AMD keep it), reboot. Desktop: check the new cachyos-recovery entry in the boot menu.
- [ ] One sudo password per run: after an `--update`, `bash -c 'sudo ls /etc/sudoers.d/'` lists no `zz-sysup-run`.
      Plancia if present: `sudo rm -f /etc/sudoers.d/sysup-askpass /etc/pam.d/sudo-nofinger`.
