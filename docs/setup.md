# Setup details

What the first run does, the one-time personal steps, optional extras, KDE and failure reports. Start from the [README](../README.md).

## What sysup sets up

`sysup` does everything:
- installs the package lists for the machine's profile via paru / flatpak
- installs missing npm or Flatpak prerequisites when their tools/apps are selected,
  and configures Flathub before installing Flatpak apps
- deploys the chosen dotfile set via stow (profile auto-detected from hostname
  until you pick one with `sysup --profile`)
- installs Codex CLI with the official standalone installer (then run `codex login`)
- enables systemd services
- boots into the DMS login screen with niri preselected (greetd, `graphical.target`, the DMS
  shell enabled for the session); Hyprland and Sway are uninstalled when nothing needs them,
  so niri and (with `--feature kde on`) Plasma are the only sessions
- replaces live config files that clash with the repo (old ones kept in
  `~/.local/state/dots/stow-replaced-<time>/`)
- clones every `projects.toml` repo on the desktop and Surface, only `dots` elsewhere
- sets up Claude Code plugins

## Personal setup (after the script)

The old printed checklist is now a set of one-time actions (`sysup --status`). Each
entry checks first and does nothing when already done; one that needs you
(a passphrase, a plugged-in device, a login) stays offered until it's done:

| Entry | Does |
|---|---|
| Set Git name and email | only if unset (default `Viridjan` / noreply address) |
| Create SSH key and add it to GitHub | `ssh-keygen` if missing, `gh ssh-key add` (after `gh auth login`) |
| Enroll fingerprint | `fprintd-enroll` if there is a reader and nothing enrolled |
| Delete fingerprint | deletes your enrolled fingerprints |
| Reset fingerprint | deletes your enrolled fingerprints, then enrolls again (terminal only) |
| Log in to Bitwarden | opens the app until it is logged in |
| Set YubiKey FIDO PIN | `ykman fido access change-pin` if the key has no PIN |
| Enroll linux-surface Secure Boot key | Surface only, only with Secure Boot on (password `surface` at the next boot) |

**Wifi passwords** travel between machines through a Bitwarden secure note
(`sysup wifi`), never through git. Once per machine: `bw login` (the
`bitwarden-cli` package). Then `sysup --actions wifi-export` on a machine that has
the networks, `sysup --actions wifi-import` on the others. Open, WPA-PSK and SAE
networks only (no 802.1x/WEP). Connecting by hand: `nmcli --ask device wifi connect
SSID`, which keeps the password off the command line and out of the journal.

DMS needs no separate init: Dotfiles copies any missing `dms/*.kdl` from the
repo and "Apply repository DMS settings" imports the overrides.

Optional, by hand:

```bash
# Windows VM — desktop only (web UI: http://localhost:8006, RDP: localhost:3389)
cd ~/Projects/dots/windows && docker compose up -d
# Shared folder: ~/Shared on host → \\host.lan\Data inside Windows (map as network drive)
```

**Calendar: Dux Calendar.** Set as default in `mimeapps`; `dsearch` and `dcal`
user services are enabled by sysup. Per machine, by hand: sign in with
`dcal account add google`, then check `dcal account list`.

**Surface only — `vjsurface`.** Run it before or after `sysup`, as often as
you like. It restores `pacman.conf`/mirrorlists that lost repos to a pacnew
overwrite, installs `linux-surface` + headers + `iptsd`, makes GRUB boot
linux-surface (CachyOS pins `GRUB_TOP_LEVEL` to linux-cachyos), checks the
touchscreen daemon and relinks dotfile folders that stow split. Every step is
a no-op when done, a failure never stops the others, and it always ends with a
summary (log: `~/.local/state/dots/vjsurface.log`).

## KDE Plasma (experimental)

Plasma can be installed **next to** niri: both sessions show at the login screen, and niri/DMS
stay set up as before. Turn it on per machine (install.sh asks once):

```bash
sysup --feature kde on && sysup --update     # off: sysup --feature kde off
```

It installs the `[feature.kde]` set from `packages.toml` (`plasma-meta`). Not tested on a real
machine yet: if something breaks, please [open an issue](https://github.com/Viridjan/dots/issues/new)
with the failing step (the failure report below has it).

## Failure reports

When a `sysup` run fails, it sends a short report (failed steps, warnings, last 200 log lines)
to the ntfy.sh topic in `packages.toml` `[report]`, with no account. Every audit (`sysup --check`,
the weekly check, the audit action) sends one too, failed or not, so its warnings reach you. An audit also
adds the repo changes that machine has and GitHub doesn't (edited dotfiles, new files), as a diff:
changes made on a machine that can't push still reach the repo that way. Same masking applies, and
the topic is public, so don't keep private notes in tracked config files. Reports are anonymous (home path, user
name and host name masked; add a name with `sysup --report-name NAME`), and secret-looking strings are masked first, but the topic is public: anyone who reads this repo can
read the reports. Receive them on the desktop (`sysup-reports` user service: saves to
`~/.local/state/dots/reports/` and shows a notification), in the ntfy phone app, or at
https://ntfy.sh/app (subscribe to the topic). Turn it off on one machine with
`[report]` `url = ""` in `~/.config/sysup/config.toml`.
