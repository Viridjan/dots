# TODO

- [ ] Switch `vectorcraft-bin` to Flathub once `ai.storyteller.vectorcraft` is published (pacman > flatpak > AUR; Flatpak adds a sandbox).
- [ ] Once desktop and Surface both run the `*craft-bin` packages (`pacman -Q vectorcraft-bin`), delete the 9 source `*craft` names from `packages.toml` [paru].remove (2026-10-25 swap).
- [ ] Surface: no Ollama (decided 2026-11-10; profile has no `ollama-model`). If `pacman -Qs ollama` lists anything installed by hand: `sudo pacman -Rns <pkg>` and `rm -rf ~/.ollama`.
- [ ] Surface/Plancia: Dux Calendar replaces Thunderbird's calendar (2026-11-10). After `sysup --actions install,stow-symlinks,services`:
      `dcal account add google` (browser sign-in), confirm `dcal account list` shows `ok`, then add the Thunderbird `user.js` from README "Calendar" (calendars + alarms off). Confirm `xdg-mime query default text/calendar` = `dev.duxlabs.calendar.desktop`.
- [ ] Make MailCraft (`mailcraft-bin`, `io.github.billsecond.mailcraft.desktop`) the default mail app: `x-scheme-handler/mailto` in `mimeapps`, Mod+Alt+M bind in `dms/binds.kdl`, Thunderbird in desktop `autostart-machine.kdl`.
- [ ] Desktop: GPU (RX 6700 XT, behind riser) links at PCIe 4.0 x8, not x16 (2026-11-29). BIOS PCIE1 back to x16
      (root port `max_link_width` = 16), card still trains x8. Power off, unplug, reseat both riser ends; if still 8,
      test the card straight in the slot (16 there = riser fault). Check:
      `cat /sys/bus/pci/devices/0000:00:01.0/current_link_width`. x8 costs ~1-2%, fine to leave.



## sysup rename (2026-11-08) — Surface and Plancia, once each

After `git pull` the old `vjupdate` and `vj` links in `~/.local/bin` point at
deleted files. Run by full path once:

```bash
~/Projects/dots/scripts/.local/bin/sysup --actions stow-symlinks,services
```

- [ ] Surface: run the command above. It links `sysup`, prunes the dead links,
      moves `~/.config/vjupdate/config.toml` to `~/.config/sysup/config.toml`, and the
      services action swaps `vjupdate-check.timer` for `sysup-check.timer`.
      Confirm: `sysup --status` shows profile `surface` and the old one-time dates;
      `systemctl --user list-timers | grep sysup-check`.
- [ ] Plancia: same command and checks (profile `plancia`).
- [ ] Both: `pacman -Q python-textual` — no longer listed; remove with
      `sudo pacman -Rns python-textual` if nothing else needs it.

## Italian spell check (2026-11-10) — Surface and Plancia, once each

- [ ] `sysup --actions install` (installs `hunspell-it`, `hunspell-en_gb`, `hunspell-en_us`).
- [ ] Joplin: add `"it"` to `spellChecker.languages` in `~/.config/joplin-desktop/settings.json` (Joplin closed).
- [ ] Whatsie: append `[spellcheck]` / `enabled=true` / `languages=en_GB, it_IT` to
      `~/.config/org.keshavnrj.ubuntu/WhatSie.conf` (Whatsie closed).
- [ ] Telegram: Settings → Advanced → Spell checker → Manage dictionaries → Italiano.

No Flatpak: `alacritty` (terminal sandboxing issues), `shelly`.

## 2026-11-24 changes — Surface and Plancia, once each

- [ ] `sysup --actions install`: swaps `dsearch-bin` (gone from the AUR) for `dux-search-bin`; next
      `--update` generates `it_IT.UTF-8` if missing (the `setlocale: LC_TIME` warning on the Surface).
- [ ] `sysup --actions stow-symlinks,dms-import`, then log out/in: `launcher-ws` binds + watcher.
- [ ] Ctrl+N in Brave opens a focused window; PiP opens floating.
- [ ] Security (2026-11-24): `sysup --actions install,services,optimize,stow-symlinks` (OpenSnitch, arch-audit,
      lynis, ClamAV + freshclam timer, /etc hardening), log out/in for the OpenSnitch UI, then
      `sysup --actions lynis` once.
- [ ] Open Notebook removed 2026-11-24 (SurrealDB root/root was LAN-reachable past ufw). Surface/Plancia, if present:
      `cd ~/Projects/open_notebook && docker compose down --rmi all; cd ~ && sudo rm -rf ~/Projects/open_notebook`.
- [ ] Craft Anything is desktop-only since 2026-11-24. Surface/Plancia: `flatpak uninstall ai.storyteller.craft-anything`.

## CachyOS 2026-11 release (2026-11-27)
- [ ] Every machine: `sysup --update`, then `sudo chwd -a -f` (cachyos-drm-awaiter replaces early KMS; drops the
      `kms` mkinitcpio hook), reboot. Desktop: check the new cachyos-recovery entry in the boot menu.
- [ ] One sudo password per run: on the run after the first `--update` with this change, the prompt asks for the
      password only (no swipe); afterwards `bash -c 'sudo ls /etc/sudoers.d/'` lists no `zz-sysup-run`.

## Autologin (2026-11-28) — Surface and Plancia, once each

- [ ] DMS Settings → Greeter → Auto login on (`greeterAutoLogin` is in the shared settings.json, but
  only the toggle writes greetd's `[initial_session]`), then `sysup --actions optimize`: puts
  `/etc/greetd/config.toml` back to root:root 0644. Reboot: the desktop opens without a password.
  Autologin can't unlock the login keyring (prompt at login): blank its password once, old password then empty new
  one (accept unencrypted). Desktop done 2026-11-29. `seahorse` → Login → Change Password, or the gnome-keyring
  `ChangeWithPrompt` D-Bus call. Check: `head -c 9 ~/.local/share/keyrings/login.keyring` prints `[keyring]`.
  Then reboot and check the daemon loads it: `journalctl --user -b -u gnome-keyring-daemon | grep invalid` must print
  nothing. gnome-keyring 51.1 writes multi-line secrets (Proton's certificate) raw into the plaintext file, which
  then fails to load ("invalid or unrecognized format", gh loses its token). Fix: replace that `secret=` value and
  its continuation lines with `binary-secret=<hex of the value>`, then `systemctl --user restart gnome-keyring-daemon`.
