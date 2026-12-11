# Desktop: niri and gaming

Workspaces, window placement, helpers and game launching.

## niri workspaces and helpers

| # | Workspace | Gets |
|---|---|---|
| 1 | social | MailCraft, WhatSie, Telegram, Vesktop |
| 2 | media | dgop (launched by hand), Spotify, Steam, Quiver Launcher |
| 3 | main | Brave at login (last session's tabs); games open here without taking focus |
| 4 | extra | everything else |

Names and order are shared by every machine (`workspace` lines in `config.kdl`; their order is the
order on the monitor). `niri-ws-order` (run at login) moves them back into that order — run it by hand
after a config reload shuffled them. Which apps open at login is per machine: `[autostart] apps` in
`packages.toml` (all), `profiles/<name>.toml`, and local `~/.config/sysup/config.toml` `[autostart]`
`add`/`remove`; sysup writes them to `~/.config/niri/cfg/autostart.kdl` (`sysup --actions stow-symlinks`).

New windows never take focus (a global `open-focused false` rule; click or
use a keybind to focus them), except Alacritty and Brave opened from ⌘Space or ⌘⏎, and password prompts (polkit, gcr, pinentry).
Telegram's media viewer opens floating, never fullscreen. Windows never stack vertically on their own: there are no consume/expel binds
except `Mod+.` (expel, to undo a drag-and-drop stack). Helpers from
[awesome-niri](https://github.com/niri-wm/awesome-niri), installed via
`packages.toml` and started in `config.kdl`:

- **nirinit** — saves the window layout every 5 min and restores it at login; apps the autostart already opens are in `dotsets/viridjan/nirinit/` skip list.
- **iio-niri** (Surface) — rotates the screen with the accelerometer.

Where new apps open (`launcher-ws`, started in `config.kdl`):

- **⌘Space launcher, ⌘⏎** — the app opens on the workspace where you pressed ⌘Space, even if you
  switched away while it loaded. Apps with their own workspace (above) still go there.
  A terminal or browser opened this way also takes focus; opened by scripts, it doesn't.
  So does a new Brave/terminal window you open from inside the app (Ctrl+N, Ctrl+Shift+N);
  Picture-in-Picture and dialogs stay unfocused.
- **Started by Claude Code or Codex** — the app opens unfocused on the workspace of the agent's
  terminal, rules included. An app that is already running opens its new window where you are.

**Shortcut and PDF overlays** (top-right, above every window, clicks and keys pass through):

- **⌘⌥K** toggles `shortcut-overlay`: the shortcuts of the focused app from
  [app-shortcuts.md](app-shortcuts.md), with "edit"/"fixed" for whether the app lets you change
  each one; niri's own shortcuts when the app isn't listed. It follows focus;
  ⌘⌥↓ / ⌘⌥↑ scroll a long list a page at a time; ⌘⌥← / ⌘⌥→ switch between the app and niri tabs.
- `pdf-overlay FILE.pdf [--opacity 0.85] [--size 1000] [--corner tr|tl|br|bl]`, then
  `pdf-overlay next | prev | goto N | opacity X | toggle | close`.
- `shortcuts [REGEX]` lists every configured shortcut (niri, fish, app key configs).

### Projector / second screen

niri can't mirror screens itself. **⌘P** (or the laptop's Display key, or "Mirror screen" in the
launcher) shows the built-in screen full screen on the other one, using `wl-mirror`; press it again
to stop. You keep working on the built-in screen.

It also starts by itself: plugging in a second screen (or logging in with one connected) mirrors
straight away, and unplugging it stops. ⌘P still turns it off while the screen stays connected.
The watcher is `mirror-screen --watch`, started at login from `packages.toml` `[autostart]`; to turn
it off on one machine, add it to `[autostart] remove` in `~/.config/sysup/config.toml`.

## Gaming

### Steam game launchers

Games stay out of the app launcher: this removes every Steam game `.desktop`
entry in `~/.local/share/applications/` (sysup's old `steam_app_*` ones, the ones
Steam creates on install, Discord's). Tracked launchers stay.
Start games from Steam; re-run after installing a game:

```bash
sysup --actions launchers
```

The same action keeps Big Picture off (no Big Picture at launch, Guide button doesn't
open it); it only edits Steam's config while Steam is closed.

### App launcher cleanup

Removes non-Steam `.desktop` launchers whose target no longer exists (uninstalled
app, deleted script), and reports installed apps not mirrored into
`~/.local/share/applications/` (informational — they're already visible via
`/usr/share/applications/`):

```bash
sysup --actions launchers   # same action as the Steam cleanup above
```

### Weekly health check

The `systemd-user` package installs `sysup-check.timer`: once a week it runs
`sysup --check` (report only, lowest priority) and shows a desktop
notification if anything failed. `sysup --status` shows the last result,
e.g. `check 2d ago: 1 failed (pacman-db)`. Run it now with
`systemctl --user start sysup-check.service`.
If another sysup is running (an `--update`), it waits up to 2 hours for it instead of skipping
the week. A malware scan that can't run (offline, definitions not updated) counts as one failed
check; the other checks still run and the results are saved.

### Security tools

- **ufw** — inbound firewall; openings in `packages.toml` `[ufw] allow`.
- **arch-audit** — part of `sysup --check`: warns when an installed package has a security
  fix waiting (run `sysup --update`); advisories without a fix are one info line.
- **ClamAV** — part of `sysup --check`, once a week: scans `~/Downloads`, `~/Shared` (Windows
  VM share) and `/mnt/data/Downloads`; warns on a hit (report in
  `~/.local/state/dots/clamscan.txt`). Signatures update daily; no always-on daemon.
- **Lynis** — `sysup --actions lynis` (menu: health): hardening index, warnings, suggestions
  (report only). `sysup --check` reminds you after 90 days without one.
- **Hardening** (from Lynis): `sysup --actions optimize`, and every update, writes stricter
  kernel settings (`/etc/sysctl.d/99-dots-hardening.conf`), blocks unused network protocols
  (dccp, sctp, rds, tipc) and turns core dumps off. Delete those files to undo.
- **fail2ban** — bans an address after 5 failed logins in 10 minutes (1 hour, through ufw).
  Only SSH is watched, and no SSH server runs now, so it only matters if one is enabled.
  Config: `/etc/fail2ban/jail.d/dots.local` (written by sysup); `sudo fail2ban-client status`.

### Unlisted and unused apps

The audit (`sysup --check`, or action `audit`) reports, never removes:

- explicitly installed packages and flatpaks that are in no package list
  (`packages.toml`, profile, local config, ignored). Sort them with `sysup --pkg` or the fix offered after the run.
  The run plan includes `known-packages.list`, so declined packages declared in
  the shared, profile, or local lists are not falsely reported as unlisted.
- apps with a launcher and no recorded use in 60 days

`sysup --update` in a terminal ends with this list whenever unlisted apps exist (Esc keeps
everything; the weekly timer and `--yes` never remove anything). On its own: `sysup --actions
prune-unlisted`. One list of every unlisted app, nothing marked: apps first, then system-looking packages (drivers,
bootloader, CachyOS settings, audio, firmware tools); kernels and other protected packages are
never offered. Marked ones are uninstalled (pacman packages only when nothing needs them, then
their unused dependencies); the rest stay as they are and show up again next time.

The audit also reports package config files you changed in `/etc` (only ones
new since the last audit), DMS started twice (service plus niri spawn), and
missing logins for installed tools (gh, SSH key, Claude, Codex,
Vesktop). `sysup --actions lostfiles` lists files no package owns
(takes about a minute).

Supply-chain checks (after the June 2026 "Atomic Arch" AUR attack):

- AUR packages whose maintainer changed since you built them, maintained by a
  known-malicious account, or gone from the AUR. A maintainer change also holds
  the pending update back; it clears once you upgrade by hand (`paru -S <pkg>`).
- AUR updates whose diff adds `npm`/`bun`/`pnpm`/`yarn` installs or `npx` are held
  for review like `curl | sh` lines.
- Package files vs. their sha256 sums (`paccheck`), every 60 days, needs sudo
  (report: `~/.local/state/dots/paccheck.txt`).
- Surface with Secure Boot on: firmware missing the 2023 Microsoft certificates.
- Firmware updates fwupd offers (BIOS, SSD, devices): each listed in the report; after a run in a
  terminal sysup asks before installing them. Plancia keeps Secure Boot off, so its Secure Boot
  key-list updates (dbx, KEK) are left out there.
- On NVIDIA machines every install/update applies CachyOS's driver setup (`chwd`) when it is
  missing, and niri's graphics-memory profile; it says when a reboot is needed.
- CPU vulnerabilities the kernel reports as unmitigated.

Usage comes from DankMaterialShell (launcher history + per-window focus time in
`~/.local/state/DankMaterialShell/`). Focus tracking began 2026-10-24, so the
unused check prints its start date until 60 days of history exist. Terminal apps
are never flagged. Standalone: `python3 scripts/.local/lib/sysup/sysup.py unused PLANDIR [DAYS]`.

### Keyboard shortcut pass-through

`Mod+Escape` toggles keyboard shortcut inhibition — when active, all keys pass through to the focused app (useful in games where niri intercepts shortcuts like `Mod+F`). Press `Mod+Escape` again to restore normal keybinds.

### Gamescope launch options

Steam games (`steam_app_*`) open tiled (⌘⇧F for fullscreen) on the `main` workspace without
taking focus, via window rules in `config.kdl`. Games run through gamescope
can't match those rules: gamescope sets no app-id and its title arrives after
the window opens. For those, use the `gamescope-media` wrapper in Steam →
right-click game → Properties → Launch Options:

```
gamescope-media %command%
```

It runs `gamescope -f --adaptive-sync --expose-wayland` at the focused
output's native size (3440×1440 desktop, 2880×1920 Surface; same line on both
machines), then moves gamescope's windows to `main` (workspace 3) without focus. It watches
for 120 s after launch; the window may flash on the current workspace first.
MTG Arena no longer uses it (2026-10-30): its launch options are
`niri msg action focus-workspace media; %command%`, so it opens as
`steam_app_2141910` and the normal rules apply.

For other gamescope options (e.g. upscaling from 1080p), call gamescope directly:
```
gamescope -f -W 3440 -H 1440 -w 1920 -h 1080 -r 165 -- %command%
```
