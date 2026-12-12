# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

GNU Stow dotfiles for CachyOS + niri. All config files live here and are
symlinked into `$HOME` via stow. `sysup` (bash, `scripts/.local/bin/sysup`)
does everything; its TOML side is one stdlib helper,
`scripts/.local/lib/sysup/sysup.py`. No TUI (vj was removed 2026-11-08). Machines are **profiles** (`profiles/*.toml`), configs are
**dotfile sets** (`dotsets/<name>/`), per-machine choices live in
`~/.config/sysup/config.toml` (not in git). Design:
`docs/superpowers/specs/2026-11-07-sysup-design.md`.

## Commands

```bash
sysup --update / --check / --status / --plan / --help              # --plan: resolved lists as tables, changes nothing; installs grouped by the `# Heading` comments in install arrays (`usage_types`; `# pkg: why` lines are notes); removal lists only show what is installed now
sysup --first-run                                               # new-machine setup (profile + KDE questions, then the run); install.sh ends with it
sysup --feature kde on|off                                      # local optional feature (packages.toml [feature.<name>] package sets)
python3 -B scripts/.local/lib/sysup/sysup.py plan /tmp/plan      # write the run plan sysup reads
sysup --actions sources,install                                   # run exactly these action IDs
python3 -B -m unittest discover -s tests -v                      # all tests (mocked; no system changes)
python3 -B -m unittest tests.test_sysup.HoldTests             # one class
python3 -B -m unittest tests.test_sysup.HoldTests.test_upgrade_holds_on_first_attempt_and_retry
SYSUP_SCRIPT=/path/to/snapshot python3 -B -m unittest ...     # run tests against a saved script copy
shellcheck -S warning scripts/.local/bin/sysup                 # pre-commit enforces -S error
bash -n scripts/.local/bin/sysup
niri validate -c ~/.config/niri/config.kdl; echo $?               # check exit code before reloading
```

Tests `source` sysup (main is guarded by a `BASH_SOURCE` check) with a
restricted `PATH` where pacman/paru/sudo/stow/git are mocks.

**Don't edit sysup in place while it runs** (`pgrep -af sysup`): bash reads
scripts by byte offset and `~/.local/bin/sysup` links to the repo file, so an
in-place write corrupts a live upgrade. Write a temp file and `mv` it over.

## Claude Code launch

Always open Claude Code from `~/Projects`, not `~/Projects/dots`:

```bash
cd ~/Projects && claude
```

Memory and project context are scoped to the working directory at launch. Opening from `~/Projects/dots` creates a separate scope — prior conversation context and memory won't load. When working on dots inside a Claude session, just `cd ~/Projects/dots` from within it.

## Repo layout

```
dots/
  packages.toml   ← package lists shared by every profile: [paru] install/remove/hold/skip, [flatpak] install
  profiles/       ← one TOML per machine type: description, hostname match, default dotset,
                    features (switches read by sysup's _has_feature), [paru]/[flatpak] install
  projects.toml   ← [[repo]] name/url cloned into ~/Projects by the repos action (first run includes it, after ssh-key)
  build-times.tsv ← committed timing history: aur:<pkg>, @pacman-per-pkg, @flatpak-per-pkg (seconds)
  dotsets/
    viridjan/     ← my dotfile set; every subdir is a stow package except profile-named dirs:
      alacritty/      → ~/.config/alacritty/
      brave/          → /etc/brave/policies/managed/  (Brave managed policy; stow -t /)
      claude/         → ~/.claude/  (settings.json, keybindings.json, statusline.sh + segment scripts)
      DankMaterialShell/ → ~/.config/DankMaterialShell/
      vj_desktop/     → ~/.config/niri/cfg/{display,input,surface-layout}.kdl (profile vj_desktop, renamed from desktop 2026-12-08; ln, not stow)
      fish/           → ~/.config/fish/  (fastfetch logo = vj-logo.txt, "Vj" in figlet Slant Relief, used as given minus each row's first and last character and with every `_` turned into a space (2026-11-29) — see fish_greeting in config.fish;
                        functions/claude.fish launches the Claude binary directly; the old tmux retry wrapper
                        used POSIX syntax that fish rejected, closing the session with [exited])
      fonts/          → ~/.local/share/fonts/  (user fonts)
      gtk-3.0/ gtk-4.0/ micro/ paru/ qt5ct/ qt6ct/ VSCodium/ → ~/.config/<same>/
      mimeapps/       → ~/.config/mimeapps.list  (set via `xdg-mime default`; then `kbuildsycoca6` or KDE apps keep the old handler;
                        `_vlc_video_defaults` (dotfiles deploy) adds every `video/*` in vlc.desktop)
      niri/           → ~/.config/niri/  (file-level links, see below)
      surface/        → same files as vj_desktop/, for profile surface
      plancia/        → same files, for profile plancia (Plancia-PC: 7900X + RTX 4070 SUPER; no output
                        block, empty xkb = system keymap, infra-only autostart; 2026-10-31)
      systemd-user/   → ~/.config/systemd/user/  (sysup-check.timer: weekly report-only --check)
      vesktop/        → ~/.config/vesktop/  (settings.json + settings/)
      cave/           → ~/.cave/  (Cave AI agent config + ollama extension)
      caveman/        → ~/.config/caveman/  (caveman plugin defaultMode = ultra)
      ollama/         → /etc/systemd/system/ollama.service.d/  (rocm.conf + limits.conf: 8 threads, 60% RAM/GPU compute; stow -t /)
      nicotine/       → ~/.config/nicotine/  (nicotine+; notification popups off. `.gitattributes` clean filter
                        .githooks/nicotine-clean blanks `passw` + drops [statistics] on commit — the live file
                        keeps both; registered by deploy_dotfiles. A pull that changes it blanks the local password)
      nirinit/        → ~/.config/nirinit/  (skip list: apps the niri autostart already opens)
  scripts/        → ~/.local/bin/ + ~/.local/lib/sysup/ (sysup.py, automount.sh)  (sysup, vjsurface, shortcuts (every configured shortcut: niri binds, fish, app key configs; `shortcuts REGEX` filters keys, `shortcuts --json` feeds shortcut-overlay: niri rows grouped by action type (`NIRI_GROUPS`), Craft apps by command-id prefix), shortcut-overlay (Mod+Alt+K: click-through top-right Quickshell panel `share/shortcut-overlay/shell.qml` with the focused app's docs/app-shortcuts.md section, niri binds otherwise; Mod+Alt+Down/Up page through it, Mod+Alt+Left/Right switch tabs (app / niri) over qs IPC (`shortcut-overlay down|up|left|right`); follows `niri msg event-stream` focus), pdf-overlay (click-through PDF on the overlay layer: Quickshell `share/pdf-overlay/shell.qml`, empty input mask, pages pre-rendered by pdftoppm; `pdf-overlay next|prev|goto N|opacity X|toggle|close` over qs IPC), start-windows, gamescope-media, social-order,
                    launcher-ws: Mod+Space (and `launcher-ws run [--app-id RE] CMD` shortcuts) record the workspace, `launcher-ws watch` moves the launched app back
                    unless a rule placed it; apps started by claude/codex go unfocused to the agent terminal's workspace; stowed --no-folding,
                    always from the repo root — tooling, not part of a dotfile set)
                  + ~/.local/share/applications/  (.desktop launchers)
                  + ~/.local/share/ollama/  (<name>.Modelfile, rebuilt by setup_ollama)
  windows/        ← NOT a stow package — Docker Compose for Windows 11 VM (dockur/windows, port 8006)
  rag/            ← NOT a stow package — Docker Compose for Milvus (rag-stack, 127.0.0.1:19530)
  .githooks/      ← NOT a stow package — git hooks (secret scan + shellcheck); registered via core.hooksPath
  .github/        ← CI: unittest suite + shellcheck on push
  tests/          ← NOT a stow package — sysup, sysup.py, backup, vjsurface unittest suites (mocked system commands)
  docs/            ← human docs split from README (2026-12-06): setup, sysup, desktop, system, claude-code, rag-tools
  docs/superpowers/ ← sysup design spec
```

Paths like `niri/.config/niri/…`, `vj_desktop/…`, `claude/…` further down are
relative to `dotsets/viridjan/` (moved there 2026-10-21).

### Profiles, dotfile sets, local config (2026-10-21)

- **Run plan.** `sysup.py plan DIR` resolves `packages.toml` + profile +
  local config into `paru-install.list paru-remove.list paru-hold.list
  paru-skip.list flatpak-install.list projects.list stow.list env`. sysup
  reads only these (`SYSUP_PLAN_DIR`). `_ensure_plan` builds a temporary one
  unless `SYSUP_PLAN_DIR` is given, choosing the profile from
  `config.toml`, else the profile whose `hostname` is a substring of the host,
  else dies with "run 'sysup --profile NAME'". `env` sets `SYSUP_PROFILE` (= `MACHINE`),
  `SYSUP_DOTSET_DIR` (empty for `none`), `SYSUP_FEATURES`.
- **Resolution:** install = packages.toml + profile + local add − local remove
  − declined − skip. Declined ≠ removed. `[paru].remove` (repo) is
  force-removed (`pacman -Rdd`, conflict swaps) only after the missing repo installs
  download (`pacman -Sw`; a failed download keeps them, 2026-12-04: node was lost); local `x` marks go to
  `paru-demote.list`: `pacman -D --asdeps`, then removed only if nothing needs
  them (`-Rns`), else kept with a "still required by" warning. Package swaps
  therefore belong in the repo list. Direct conflicts need no list: `_install_list`
  passes `--useask --ask=4`, so pacman removes the conflicting package in the same
  transaction, after the new one built (2026-11-01). `--useask` is required for
  AUR targets: paru checks their conflicts itself and, under `--noconfirm`, fails
  with "can not install conflicting packages" without it. A recorded package
  failure never aborts the phase (`install_all` returns 0; the recap sets the exit). Skipped, with a warning,
  when `_protected_conflicts` (`paru -Si` "Conflicts With") hits a protected
  package. `[flatpak].remove` → `flatpak-remove.list`, uninstalled after installs; `[flatpak.replace]` `"old" = "flatpak:ID"|"paru:NAME"` waits until the replacement is installed (`_remove_flatpaks`). A failed repo upgrade skips new installs; an AUR build failure (`SYUU_FAIL_DETAIL` "AUR build failed:") doesn't. `_PROTECTED_PKG_RE` (kernels, firmware,
  ucode, limine, base, glibc, pacman, keyrings…) is never removed by any path.
- **Other plan lists:** `systemd-enable.list`/`systemd-user.list` (`[systemd]
  enable/user`), `npm-install.list` (`[npm]`), `uv-install.list` (`[uv]`),
  `ufw-allow.list` (`[ufw] allow`, applied by `ufw_allow` at the end of the
  services action; add-only) —
  repo + profile, no local overrides. `ignore.list` = local `[ignored]`.
  `known-packages.list` contains all declared shared/profile/local install
  names before declined selections are filtered out. The audit reads it to
  treat declined packages as known, not unlisted.
- **Setup checks:** Claude setup checks `plugin list --json` at user scope
  before installing plugins; Graphify is a CLI-installed skill, checked via
  `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/graphify/SKILL.md`, not a marketplace
  plugin. REA (`rea-agents` in `[npm]`, `ghidra` backend in `[paru]`): `_setup_rea`
  runs `rea setup --yes` for Claude (+ Codex if installed) when `claude mcp get rea`
  fails; MCP entries are untracked, the skill is tracked. Keep installation error output visible. Empty `[once]` history does
  not prove that a system feature is unconfigured.
- **Package failures:** conflict removal/demotion require an exact installed
  package name, not merely a provider. Install conflicts skip mirror retries;
  other failures retain the retry and include the last package error in the
  recap. CachyOS package names are `dux-shell` and `dux-gop`; binaries/service
  names such as `dms` remain unchanged.
- **Unlisted packages:** explicit installs (`pacman -Qeq` + flatpak apps) in
  no list, not skipped/removed/ignored. Sorted with `sysup --pkg
  {shared,profile,local,remove,ignore} NAME…` or the post-run fix (`sysup.py
  add`): shared/profile go through `add_to_list`, which keeps comments and
  refuses to write TOML that doesn't parse — commit afterwards; local/remove/
  ignore edit the local config (remove = demote, paru only).
- **Report identity (2026-12-08).** Anonymous: `_redact` also masks the host name (`<host>`), the header
  says `from: anonymous`; `sysup --report-name NAME` (local `[report] name`, plan env `SYSUP_REPORT_NAME`)
  adds it to the header and title (`… on <profile> (NAME)`).
- **Failure reports (2026-12-06).** `_cleanup` → `_send_report` when a run exits nonzero (not 130/143), and
  after every audit (`check()`/`phase_audit` set `_REPORT_AUDIT`, 2026-12-08: title `sysup audit on …: N failed, N warnings`,
  tag `white_check_mark` when clean → the listener notifies at normal urgency):
  audits also run `check_local_changes`: `git diff @{u}` (minus build-times.tsv) + new file NAMES only (contents would reach the public topic unfiltered, 2026-12-09), capped
  3000 lines, into the report's `== Local repo changes` section (machines that can't push, e.g. Plancia);
  `curl -T` of a `_redact`ed report (failed `_record`s, `WARNINGS`, `tail -200` log; `$HOME`→`~`, `$USER`→`<user>`,
  `SECRET_RE` from `scripts/.local/lib/sysup/secrets.sh`, also sourced by `.githooks/pre-commit`) to plan env
  `SYSUP_REPORT_URL` = `report_url()`: local `[report] url` (""=off) over `packages.toml` `[report] ntfy` (public
  ntfy.sh topic, no auth). Receiver: `sysup-reports` (scripts) as user unit `sysup-reports.service` (desktop
  `[systemd].user`): streams `<url>/json?since=<last id|12h>`, saves `~/.local/state/dots/reports/*.txt`, notify-send.
- **Optional features (2026-12-06).** Local `features = [...]` (`sysup --feature NAME on|off`, `sysup.py feature`)
  add to the profile's; `packages.toml` `[feature.<name>] paru/flatpak` lists install when active
  (`feature_pkgs`). `kde`: `plasma-meta` next to niri, untested (README/docs/setup.md ask for issues). dms.service is
  wanted by `niri.service`, so it doesn't start in Plasma.
- **Features** replace every old `MACHINE == desktop|surface` check:
  `linux-surface`, `desktop-services`, `cpu-performance`, `amd-gpu-tuning`,
  `ollama-model`, `windows-vm`, `data-partition` (desktop: dotfiles deploy sets qBittorrent's
  `Session\DefaultSavePath` to `/mnt/data/Downloads`, skipped while qBittorrent runs), `rag-stack` (desktop: `_setup_rag` in the claude action starts
  Milvus from `rag/` and registers the claude-context + godot MCPs for Claude/Codex; npm/uv/
  `lightrag@summit` (:9621) + `lightrag@dots` (:9622) user units from template `lightrag@.service`, one per document set; docs indexed by `lightrag-index <project>` (scripts; set + sources from the project's `.lightrag.json`); `lightrag-index@dots.timer` (desktop `[systemd].user`) re-indexes daily (`lightrag-hku[api] --with ollama`: [npm]/[uv] entries may carry installer args); `nomic-embed-text` pulled; see `docs/rag-tools.md`),
  `lts-kernel` (desktop, plancia, 2026-12-05: optimize's `_limine_lts_default` puts `*lts` first in
  `/etc/default/limine` `BOOT_ORDER` (`SYSUP_LIMINE_DEFAULT`) + `limine-update`; both kernels listed in
  the profile, mainline = fallback entry. Surface: `vjsurface` picks `linux-surface-lts` when
  `pacman -Si` finds it, else `linux-surface`),
  `no-dev-logins` (plancia, 2026-12-08: `check_logins` skips GitHub, SSH key and Claude),
  `no-secure-boot` (plancia, 2026-12-08: Secure Boot stays off — `check_firmware` drops dbx/KEK/db/UEFI CA
  updates, `check_secureboot_certs` skips),
  `all-repos` (desktop, surface: every projects.toml repo),
  `nvidia` (plancia; every install/--update runs `_nvidia_setup`: the niri VRAM profile + `sudo chwd -a -f` while
  mkinitcpio still has `kms` and no `10-chwd-kms.conf` drop-in, then warns "reboot needed" (2026-12-08); also the one-time
  `nvidia-niri` action — niri wiki's GLVidHeapReuseRatio=0 app profile in
  `/etc/nvidia/nvidia-application-profiles-rc.d/`; `sysup --status` hides one-time
  actions whose `ONCE_FEATURE` (sysup.py) the profile lacks). New machine-dependent behaviour → new feature
  name in the profile + `_has_feature <name>` in sysup.
- **Stow** deploys `stow.list` (local `[select] dotfiles`, default every package in
  the set) from `SYSUP_DOTSET_DIR`; `scripts` always from the repo root.
  **Profile variants:** a package dir `<pkg>@<profile>` (e.g. `alacritty@surface/`) is
  stowed INSTEAD of `<pkg>/` on that profile (`stow_pkgs`); with no `<pkg>/` it is a
  profile-only package. Whole-package copy, not an overlay: stow can't put one file over
  a folded dir. `[select] dotfiles` names the base. `deploy_dotfiles` runs
  `_unstow_unticked` before stowing, so a swap drops the old links first. niri has no
  variants (machine files: `dotsets/<set>/<profile>/`). Dotset
  `none` → only `scripts`; DMS import/export warn and skip.
- **`--actions A,B`** runs exactly those action IDs (`MENU_ORDER`),
  no menu; unknown IDs die. `_record` also appends `name\tstate` to
  `SYSUP_RESULT_FILE` when set. Configure actions record `action:<id> ok` via
  `_act`; `_stamp_once` (end of `bootstrap`) passes those IDs to
  `sysup.py once-done`, which stamps the one-time ones in `[once]`.
- **Config flags** (no lock, no plan run): `--profile NAME [--dotset SET]`
  (`sysup.py choose`), `--pkg WHERE NAME…`, `--status` (+ backup tags),
  `--skip-once ID`. Bare `sysup` opens the menu (TTY + fzf), else prints help.
- **Display** (2026-11-01): local `[display]` `text_scale` (hand-edited) → plan env
  `SYSUP_TEXT_SCALE` → `_apply_display` (in `_stow_niri_cfg`) sets
  `gsettings … text-scaling-factor`.
- **Local config** keys: `profile`, `dotset`, `github` (repo-menu account; unset = `gh api user` login), `[display]`, `[paru]/[flatpak] add/remove`,
  `[declined]`, `[ignored]` (unlisted installs not to report), `[once]` (date
  or "skip"), `[select]` (`dotfiles`/`repos` subsets; missing = all). Path
  `~/.config/sysup/config.toml`, override with `SYSUP_CONFIG`. `sysup.py`
  moves `~/.config/sysup/config.toml` there once (`migrate_config`; `[last]`
  dotfiles/repos → `[select]`), never over an existing new file; `vjsurface`
  reads the old path until then. Saved atomically, whole file: comments are not kept (header says so).
- **Profile rename (2026-12-08):** `desktop` → `vj_desktop`. `PROFILE_RENAMES` in sysup.py rewrites a local
  config's old name (`effective`); `dotsets/viridjan/desktop` is a compatibility symlink (symlinked dirs are
  never stow packages) until the desktop has relinked; profile `set_hostname = "vj-desktop"` → plan env
  `SYSUP_SET_HOSTNAME` → `_set_hostname` (start of the services action, `hostnamectl hostname`).
- **Adding a friend:** `profiles/<name>.toml` for their hardware and/or
  `dotsets/<name>/` with their stow packages (+ `<profile>/` dirs for niri
  machine files). `.gitignore` secret rules use `dotsets/*/`, so they apply to
  every set.

`niri` uses **file-level symlinks** — the `cfg/` and `dms/` directories are real, but individual `.kdl` files are symlinked. `scripts` is stowed `--no-folding`: `~/.local/bin` is a real directory with per-file links to the tracked scripts (incl. `sysup`), so installers (npm -g, uv, codex, AppImages) write there and never into the repo. All other packages use directory-level symlinks.

Before 2026-09-25 `~/.local/bin` was a folded link into `scripts/.local/bin/`, so every installer wrote into the repo. One-time migration per machine (on the Surface: run it **before** `git pull`, since the pull deletes the tracked installer links it still serves from PATH):
```bash
bash <<'EOF'
set -eu
B=~/Projects/dots/scripts/.local/bin
KEEP=" sysup start-windows start-open-notebook start-keep "
[ -L ~/.local/bin ] || { echo "already unfolded"; exit 0; }
T=$(mktemp -d ~/.local/bin-migrate.XXXX)
for f in "$B"/* "$B"/.[!.]*; do
  [ -e "$f" ] || [ -L "$f" ] || continue
  n=${f##*/}; case "$KEEP" in *" $n "*) continue;; esac
  mv -n -- "$f" "$T/" && [ ! -e "$f" ] && [ ! -L "$f" ] || { echo "FAILED: $n (staging: $T)"; exit 1; }
done
cd ~/Projects/dots && stow --no-folding --restow -t ~ scripts
mv -n -- "$T"/* ~/.local/bin/ && rmdir "$T"
EOF
```

`claude` may need `sysup --adopt` on a fresh machine (absorbs existing real files, backing them up first).
`~/.claude` is unfolded (file-level links). Claude Code writing a memory file or plugin script replaces its link with a real file → `stow conflict in 'claude'`. `_warn_unfolded` skips `.claude` (unfolded on purpose). `ponytail-statusline.sh` is untracked + ignored (the plugin rewrites it every session; `statusline.sh` reads the plugin cache copy). If live is newer: `mv` it over the repo copy, then `stow --restow -t ~ claude`.

`vj_desktop/`, `surface/` and `plancia/` inside a set are not stow packages: `_stow_niri_cfg` links the files of the dir named after the active profile.

## Niri config structure

**IPC helpers (2026-10-28, from awesome-niri):** `config.kdl` starts
`nirinit` (niriusd/nirius dropped 2026-12-08 with the app binds; oniri, which auto-maximized a lone window, was dropped
2026-10-31 at user request and is in `[paru].remove`). No vertical stacking: niri_tilemod (auto-stack) was
dropped and the `consume-or-expel` binds removed; `Mod+Period` still expels. Surface
also runs `iio-niri listen --monitor eDP-1`. Screencast uses the GNOME portal picker
(niri-autoselect-portal dropped 2026-11-10: it closed Vesktop streams); `Mod+Ctrl+S` /
`Mod+Ctrl+Shift+S` set niri's dynamic cast target, a picker entry. nirinit 0.1.x relaunches
saved windows by app_id; add autostarted apps to its skip list.

```
niri/.config/niri/
  config.kdl          ← entry point; layout/animations/input/misc/keybinds/window-rules
                        mostly live INLINE here (see "Resolved 2026-08-24" note below) +
                        `include` for machine-specific and dms/ overrides
  cfg/                ← empty as of 2026-08-24; only machine-pkg files symlink here (below)
    display.kdl         (NOT in niri pkg — comes from vj_desktop/ or surface/; SOLE output source for DP-1)
    input.kdl           (NOT in niri pkg — comes from vj_desktop/ or surface/; keyboard layout)
    surface-layout.kdl  (NOT in niri pkg — comes from vj_desktop/ or surface/; machine-specific overrides)
  dms/                ← DankMaterialShell overrides; NOT stow-symlinked (copied via the export / dms-import actions)
    alttab.kdl        (recent-windows corner-radius — REGENERATED by DMS every start, don't hand-edit)
    binds.kdl         (keybinds — the live source; genuinely NOT regenerated, safe to hand-edit)
    colors.kdl        (Material You focus-ring/border colors — DMS regenerates live; the REPO copy is
                       authoritative and is pushed back live by dms-import; export skips it)
    cursor.kdl        (not regenerated, safe to hand-edit)
    layout.kdl        (gaps, border/focus-ring widths, corner-radius — REGENERATED every start, DO NOT EDIT)
    outputs.kdl       (deleted from the repo 2026-08-25 + include removed. DMS recreates it at every
                       start as a 0-BYTE EMPTY file — the old `output "DP-1"` block with unconditional
                       VRR does NOT return on its own. Real content is written only when display
                       settings are applied via DMS's Display panel. See the one-click trap below.)
    windowrules.kdl   (0 bytes; imported by sysup but not included — harmless)
    wpblur.kdl        (layer-rule for namespace `dms:blurwallpaper`; included since 2026-08-25.
                       Currently matches NOTHING live — DMS only creates that layer when
                       `blurredWallpaperLayer`/`blurEnabled` are true in DankMaterialShell/settings.json,
                       and both are false. Included so it works if blur is ever switched on.)
```

### Include order in config.kdl

```
cfg/autostart (optional; generated by sysup from [autostart]) → cfg/surface-layout → cfg/input  (machine-specific; from vj_desktop/ or surface/ pkg)
→ dms/colors → dms/layout → dms/alttab → dms/binds → dms/cursor → dms/wpblur
→ cfg/display  (sole output source; dms/outputs is deliberately NOT included)
```

**Merge semantics differ by node kind — this is a trap (corrected 2026-08-25):**

| Node kind | Example | Duplicate across includes | Duplicate in ONE file |
|---|---|---|---|
| Keyed | `output "DP-1"` | **FIRST wins**, silently | allowed |
| Singleton | `layout`, `input` | fields merge; **LATER wins** on conflict | **hard error**, `duplicate node` |

This file previously documented one blanket rule ("later includes override earlier ones... verified for `output` blocks specifically"). That was **wrong for `output`** and cost days of misdiagnosis — every edit to `cfg/display.kdl` was silently inert because `dms/outputs.kdl` was included first and won. Fix was to drop the `dms/outputs.kdl` include entirely.

Both rows were proven empirically on 2026-08-25, not assumed:
- **Keyed/first-wins:** injected `output "DP-1" { position x=0 y=777 }` *before* the `cfg/display.kdl` include (which sets `y=0`); `niri msg outputs` reported `Logical position: 0, 777` — the earlier block.
- **Singleton/later-wins:** added a temp include with `layout { gaps 40 }` *after* `dms/layout.kdl` (which sets `gaps 4`); tile height went 1432 → 1360 (= 1440 − 2×40) — the later include.

**Verifying an output change live is tricky** — `niri msg action load-config-file` does *not* force a modeset on an already-connected output, so an ignored `mode` looks identical to an unapplied one. Use `position` (applies live) as the probe when testing which block wins, not `mode`. See `[[niri-gaming]]`.

**Resolved 2026-08-24 (previously "KNOWN DRIFT"):** `niri/.config/niri/cfg/` used to hold `animation.kdl`, `autostart.kdl`, `keybinds.kdl`, `layout.kdl`, `misc.kdl`, `rules.kdl` — all real files, correctly symlinked live, but never `include`d in `config.kdl`, so niri never read them. Diffed each against its live equivalent and resolved per-file:
- `cfg/misc.kdl`, `cfg/autostart.kdl` — pure duplicates of `config.kdl`'s inline `environment{}`/`hotkey-overlay{}`/`screenshot-path`/`prefer-no-csd` and the (empty, points to `autostart-machine.kdl`) stub. **Deleted**, no functional loss.
- `cfg/keybinds.kdl` — heavy overlap with `dms/binds.kdl` plus real conflicts (e.g. `Mod+Shift+Left` bound to `focus-monitor-left` here vs `move-column-left` in `dms/binds.kdl` — re-including as-is would have hit the duplicate-keybind silent-reload-failure trap below). **Deleted**; ported the 3 genuinely-missing binds (`Mod+E` dolphin, `Mod+B` brave-browser, `Mod+TAB` focus-workspace-previous) into `dms/binds.kdl` instead.
- `cfg/rules.kdl` — had a mix of genuinely-missing rules (dgop-monitor/spotify-player-TUI/vesktop/libreoffice column widths, thunderbird/whatsie/TelegramDesktop → social workspace, steam-game fullscreen+VRR) and one broad, risky global rule (`open-focused false` with no `match` — would've silently stopped *any* newly-opened window from grabbing focus unless a more specific rule said otherwise). **Deleted**; ported the safe additive rules into `config.kdl`'s existing inline `window-rule` blocks, skipped the global-focus rule per user decision (see `[[niri-gaming]]` memory). Reversed 2026-11-08: a global `open-focused false` rule is now the first inline `window-rule` in `config.kdl`, at user request. 2026-11-24: no niri exception — `launcher-ws watch` focuses Alacritty/`brave-*` only when they are the first window after a launcher (⌘Space) or shortcut (`launcher-ws run`, ⌘⏎/⌘⌥B) record; script-opened ones stay unfocused (user: "strictly by shortcuts and launcher"). Also focused: a non-floating terminal/browser window opened while the same app has focus (Ctrl+N / Ctrl+Shift+N in Brave). 2026-11-28: password prompts take focus (rule after the global one: `polkit-kde-authentication-agent`, `gcr-prompter`, `pinentry`). Telegram (`org.telegram.desktop`): `open-fullscreen false` (its media viewer asked for fullscreen on every image) + title `^Media viewer$` floats (title unverified).
- `cfg/layout.kdl`, `cfg/animation.kdl` — real value conflicts with what's actually live via `dms/layout.kdl`/inline `config.kdl` (gaps 13px vs live 4px, focus-ring 4px vs live 2px, corner-radius 15px vs live 12px, snappier critically-damped springs vs live's bouncier ones). User chose to keep the current look/feel rather than restore these. **Deleted**.
- machine-pkg `cfg/input.kdl` (`vj_desktop/`/`surface/`) — set `layout "us" variant "intl"`, genuinely missing (inline `input{}`'s `xkb{}` was empty, silently falling back to system locale instead of the documented "us intl"). **Restored** — added `include "cfg/input.kdl"` to `config.kdl`.

`niri/.config/niri/cfg/` is now empty (nothing left to symlink there); `_stow_niri_cfg` in sysup no longer has a loop for it — only the machine-pkg loop (`display`/`input`/`surface-layout`) remains.

### What to edit

- **Output config** (resolution, refresh rate, VRR): edit `cfg/display.kdl` (vj_desktop/surface pkg) directly — it is the **only** `output` block in the tree, because `dms/outputs.kdl` is no longer included. Do **not** re-add that include hoping "last wins": keyed nodes take the FIRST occurrence, so re-adding it before this file would silently make every edit here inert again (see Merge semantics above). Reload live without a relogin: `niri msg output <name> mode "<mode>"` / `niri msg output <name> vrr [--on-demand] on|off` — **temporary**, not saved to file, and it *outlives a config reload* (niri keeps the override until the file's output config actually changes), so it is easy to mistake a stale CLI override for a working config. A plain `niri msg action load-config-file` reloads the config but does **not** force a live modeset on an already-connected output. Validate first with `niri validate -c ~/.config/niri/config.kdl` and **check its exit code** — a parse error aborts the reload silently, leaving the last-good config running and making a broken test look like "nothing changed".
- **Layout/animations/misc/screenshot-path**: edit inline in `config.kdl` directly (the `layout {}`, `animations {}`, `input {}`, `environment {}` blocks near the top, `screenshot-path` near the bottom). Nothing under `cfg/` handles these anymore — see "Resolved 2026-08-24" above for why.
- **Keybinds**: edit `dms/binds.kdl` — the sole live source. Confirmed *not* regenerated by DMS (unlike `colors`/`layout`/`alttab`/`wpblur`/`outputs` — see the regeneration table below), so hand edits stick. But it's a live *copy* under `~/.config/niri/dms/`, not a symlink — edit the repo file then `cp` it live (or `sysup --actions dms-import`) to apply.
- **Workspaces** (2026-10-29; names shared by every machine, declaration order = monitor order, `niri-ws-order` at login restores it): 1 social, 2 media (dgop, Spotify since 2026-11-17, Steam and Quiver launchers),
  3 main (named games until 2026-12-06; games and the login Brave open there unfocused; `steam_app_*`, Dota 2, `gamescope-media`,
  anything Quiver Launcher starts: `quiver-games` watcher, parent-pid match, X11 pid via xdotool), 4 extra (was main).
  `social-order` (desktop autostart) orders the social columns once all four opened: Whatsie,
  Telegram, Vesktop, MailCraft (default mail app + `mailto` handler since 2026-12-04).
  A workspace added by reload lands at index 1 live: run `niri-ws-order`. Renaming live: `niri msg action set-workspace-name`
  without a reload, then `niri-ws-order` (a reload after a rename shuffled them, 2026-12-06).
- **Brave's app-id is `brave-origin`** (not `brave-browser`): match `^brave-`. Its PiP title follows the UI language (`Picture-in-picture` en-GB, `Picture in picture` en-US/it; strings in `/opt/brave-origin-bin/locales/*.pak`) — the PiP and width rules never matched until 2026-11-24.
- **Window rules**: edit the inline `window-rule {}` blocks in `config.kdl` (per-app column widths, workspace assignments, gaming fullscreen/VRR rules are all there together, in file order — later rules override earlier ones for the same property on a matching window).
- **Machine-specific niri overrides**: both `vj_desktop/` and `surface/` packages provide identically-named `.kdl` files under `cfg/`. `sysup` symlinks the active machine's version into `~/.config/niri/cfg/`. `config.kdl` includes them unconditionally — the machine-specific content differs, or one side is empty. Current files:
  - Login apps (2026-12-06, replaced `autostart-machine.kdl`): `[autostart] apps` (shell commands) in `packages.toml` + profile + local `[autostart]` add/remove → `resolve()` → plan `autostart.kdl` (`spawn-sh-at-startup`, `json.dumps` escaping) → `_stow_niri_cfg` copies it to `~/.config/niri/cfg/autostart.kdl` (real file; `include optional=true`, so a machine without it still validates). Placement stays in config.kdl window rules. Desktop's list includes the `niri msg output DP-1 vrr off` line (2026-08-25). Vesktop launches via XDG autostart (`~/.config/autostart/vesktop.desktop`). Terminal for spawned TUIs is `alacritty`.
  - `input.kdl` — sets keyboard `layout "us" variant "intl"` (both machines); surface additionally tunes touchpad/touchscreen/stylus.
  - `surface-layout.kdl` — surface sets `proportion 0.8` **twice** (0.5 until 2026-11-01): once in a `layout { default-column-width }` (singleton — wins over `config.kdl`'s inline empty one, since later-wins) and once in a bare `window-rule { default-column-width }` (repeatable — included after the inline per-app width rules, so it overrides all of them). Desktop is a comment-only stub.
  - To add a new machine-specific override: create the `.kdl` in both `vj_desktop/` and `surface/` packages, add `include "cfg/<name>.kdl"` to `config.kdl`, and add `<name>` to the `for f in ...` loop in `sysup`'s `_stow_niri_cfg` (the machine-pkg loop — `display input surface-layout`).
  - Content common to both machines but that needs to differ slightly: put shared parts in `config.kdl` inline, machine-specific delta in the per-machine file.
- **DMS overrides** — direction depends on whether DMS regenerates the file:
  - `DMS_MANUAL` (`alttab` `binds` `cursor` `layout` `windowrules` `wpblur`): edit **live** under `~/.config/niri/dms/`, then `sysup --actions export` to copy into the repo and commit. Note the array name overstates things — only `binds`, `cursor` and `windowrules` are truly hand-editable; `layout`, `alttab` and `wpblur` get regenerated from `settings.json` at every DMS start, so hand edits there are lost (change the DMS setting instead). They stay in this list because regeneration is deterministic, so exporting them is a harmless no-op.
  - `DMS_AUTO` (`colors.kdl`): edit the **repo** copy, then `sysup --actions dms-import` to push it live. Export skips it on purpose — see below.
  - Either way, reload with `niri msg action load-config-file`.
- **Do not** hand-edit `dms/colors.kdl` *live* — DMS regenerates it and your edit is lost. To change colors, edit the **repo** copy and run `sysup --actions dms-import` (pushes repo→live) + `niri msg action load-config-file`. The export action deliberately skips `colors.kdl` so DMS's regenerated version can't overwrite your curated one.

  **Why that matters (2026-08-25 audit):** `dms_export` used to blanket-`cp` every live `*.kdl` into the repo, including auto-generated ones. That silently reverted the repo's green focus-ring (`#4caf50`) and forest shadow (`#0d3320CC`) to DMS defaults in commit `ff2cd4e` (2026-06-17) — a commit whose message was about unrelated sysup changes — and it went unnoticed for two months while this file kept documenting green as current. `dms_export` is now restricted to `DMS_MANUAL`, and `dms_import` additionally pushes `DMS_AUTO` (`colors.kdl`) back live. Current colors are DMS-default purple; that's the deliberate choice as of 2026-08-25, not drift.

  **⚠ The one-click trap (verified 2026-08-25):** with `include "dms/outputs.kdl"` removed, `dms config resolve-include niri outputs.kdl` reports `included:false`, so DMS's **Settings → Display** shows a *"First Time Setup"* box: *"Click 'Setup' to create the outputs config and add include to your compositor config."* That button calls `fixOutputsInclude()`, which backs up `config.kdl`, **re-adds the include**, and regenerates a full `output` block. Since keyed nodes take the FIRST occurrence, the re-added include lands before `cfg/display.kdl` and silently makes it inert — **one click restores the flicker bug**. Don't press it; if pressed, delete the include line again. It is only ever triggered by that button, never automatically.

  **Which files DMS actually regenerates (measured by restarting `dms.service`, not assumed):**

  | Regenerated every start | Only on settings change | Never (truly hand-edited) |
  |---|---|---|
  | `layout.kdl`, `alttab.kdl`, `wpblur.kdl` (journal logs "Generated … config at …"), plus `outputs.kdl` as a 0-byte stub | `colors.kdl` (theme change), `outputs.kdl` content (Display panel) | `binds.kdl`, `cursor.kdl`, `windowrules.kdl` |

  The three regenerated files are rebuilt **deterministically from `DankMaterialShell/settings.json`** — after a restart they came back byte-identical to the repo copies, so the export action round-trips them harmlessly. But editing them by hand is pointless: the next DMS start overwrites your edit. The older blanket claim that DMS rewrites its files "within seconds of every session start regardless of content" was too broad — `binds.kdl` and `cursor.kdl` are genuinely untouched.

## Stow operations

The repo lives at `~/Projects/dots`, so stow's default target (the parent dir) is `~/Projects`, not `~`. Always pass `-t ~`.

```bash
# Full bootstrap or re-apply everything (idempotent)
bash scripts/.local/bin/sysup

# Same, non-interactive (no prompts)
sysup --yes

# Update = the install action (upgrade + install every missing listed package/flatpak/tool) + clean caches
sysup --update

# Audit installed software: orphans, rebuilds, pacnew, firmware
sysup --check

# Interactively install/remove CachyOS kernels
sysup --actions kernels

# Detect internal partitions and add to /etc/fstab interactively
sysup --actions automount

# Apply CachyOS tuning (idempotent): CPU governor, disable NM-wait-online,
# mask lvm2-monitor, rate-mirrors 2h delay, AMD GPU performance udev rule,
# VerbosePkgLists on in pacman.conf (one package per row; was turned OFF until 2026-11-14;
# since 2026-11-24 also re-checked before every upgrade by _pacman_verbose_lists;
# _pacman_download_timeout there too (2026-11-27): comments out CachyOS's DisableDownloadTimeout,
# which let a stalled download (dead hotspot) hang paru -Syuu forever;
# _ensure_locales there too: generates locales /etc/locale.conf names but locale -a lacks;
# _system_hardening too (2026-11-24, Lynis): /etc/sysctl.d/99-dots-hardening.conf,
# modprobe.d (dccp/sctp/rds/tipc off), coredump.conf.d + security/limits.d (no core dumps),
# fail2ban/jail.d/dots.local
# (backend systemd, banaction ufw, sshd jail; fail2ban in [systemd].enable), lynis/custom.prf
# (skip-test for every suggestion decided against). COPIED, not stowed:
# /home mounts after systemd-sysctl at boot. Skipped: umask 027 (AUR builds would ship
# files others can't read), modules_disabled, sysrq=0, bpf_jit_harden (OpenSnitch eBPF));
# _no_boot_splash (2026-12-07, user): drops `splash` from limine KERNEL_CMDLINE / GRUB_CMDLINE_LINUX*
# + limine-update / grub-mkconfig (stamp no-splash only after the rebuild): text boot, no Plymouth dots screen;
# every limine-update goes through _limine_update: output de-ANSI'd/one line (its WARNINGs → warn), and a config
# it reports as conflicting (/boot/EFI/limine/limine.conf, read when firmware starts \EFI\limine\limine_x64.efi)
# is moved to <file>.sysup-old, then it reruns
# _fake_joysticks_off (2026-12-12, also before every upgrade): /etc/udev/rules.d/71-dots-not-joysticks.rules drops
# ID_INPUT_JOYSTICK from the ASRock LED Controller (26ce:01a2, desktop RGB = js0): Unity games (Silksong) took it as the gamepad
sysup --actions optimize

# Add pam_gnome_keyring.so to /etc/pam.d/greetd (idempotent; fixes keyring unlock prompt)
sysup --actions keyring-pam

# Save live settings → repo (then commit): DMS overrides ~/.config/niri/dms/*.kdl (not colors)
# Merged 2026-11-24 from dms-export + snitch-export (OpenSnitch removed 2026-12-02);
# old IDs (also steam-launchers/app-launchers → launchers, python-rebuild → rebuild)
# still work as ACTION_ALIASES in sysup.
sysup --actions export

# Sync DMS overrides: repo → live (skips auto-generated files)
sysup --actions dms-import

# Remove Steam game .desktop launchers (games start from Steam) + keep Big Picture off,
# then stale non-Steam app launchers
sysup --actions launchers

# Rebuild packages flagged by rebuild-detector or built for an old Python
sysup --actions rebuild

# Interactively merge .pacnew files (pacdiff; overwrites keep a .bak)
sysup --actions pacnew-merge

# Let stow adopt conflicting files (backs them up to
# ~/.local/state/dots/adopt-backup-<ts>/ first)
sysup --adopt

# Also wipe ~/.cache/paru and ~/.cache/yay during cleanup
sysup --clean

# Skip specific bootstrap phases (space-separated).
# ONLY these five names work — they are matched against the phase names passed
# to _run_phase. `SKIP_PHASES="mirrors keyrings"` (documented here until
# 2026-09-15) matched nothing and silently skipped no phases: mirrors/keyrings
# are stamp names, throttled by _needs_run, not phases.
SKIP_PHASES="sources install dotfiles configure audit" sysup

# Re-apply all packages at once (scripts, the chosen set incl. niri links + /etc packages)
sysup --actions stow-symlinks

# By hand
cd ~/Projects/dots && stow --no-folding --restow -t ~ scripts   # keeps ~/.local/bin a real dir
cd ~/Projects/dots/dotsets/viridjan && stow --restow -t ~ <pkg>
sudo stow -d ~/Projects/dots/dotsets/viridjan --restow -t / ollama brave   # root target

# Remove a package
cd ~/Projects/dots/dotsets/viridjan && stow -D -t ~ <pkg>
```

`niri` is not stowed — DMS owns `~/.config/niri/`. Re-run `sysup` to refresh symlinks.

### Adding a new config package

```bash
# 1. Create package structure mirroring the target path
mkdir -p ~/Projects/dots/dotsets/viridjan/<pkg>/.config/<pkg>

# 2. Copy live config into the package
cp -r ~/.config/<pkg>/. ~/Projects/dots/dotsets/viridjan/<pkg>/.config/<pkg>/

# 3. Remove the real directory so stow can create the symlink
rm -rf ~/.config/<pkg>

# 4. Stow it
cd ~/Projects/dots/dotsets/viridjan && stow -t ~ <pkg>
```

Result: `~/.config/<pkg>` becomes a directory symlink into the repo. App writes go directly into the repo from then on. sysup deploys every dir in the set unless local `[select] dotfiles` lists a subset.

## Package lists and project cloning

**LibreOffice removal (2026-10-30).** Neither edition belongs in `[paru].install`.
Both `libreoffice-fresh` and `libreoffice-still` are in the shared `[paru].remove`
list, consumed by `_remove_conflicts` during install and update actions. The
LibreOffice window rule was removed from niri's `config.kdl`. The direct
uninstall attempt in this session required an interactive sudo password and
did not run; do not assume the local package is already uninstalled.

**Unused-app cleanup (2026-10-30).** Judged by DMS launcher `lastUsed` + newest
mtime of each app's config/data dirs (the unused report's idle verdicts need 60 days of
wellbeing, from 2026-12-22). Dropped from the lists and uninstalled: kicad +
kicad-library (also in `[paru].remove`), goverlay, protonup-qt, meld, gwenview,
zathura(-pdf-poppler), btop, unsloth, nicotine+ (re-added 2026-11-03), kolourpaint, firefox, geany,
vial-appimage, flatpaks xemu/Supermodel/melonDS/RetroArch/PPSSPP/ScummVM/
protonmail-bridge/xclicker (+ unlisted OrcaSlicer). Kept on purpose: gparted,
pavucontrol, the `*craft-bin` suite. **One app per scope (2026-12-08, user):** removed via
`[paru].remove` / `[flatpak].remove` — freecad (SolidCraft), spotify-player (Spotify app),
chromium (start-windows uses `brave-origin --app`), dux-files-bin (Nautilus), thunderbird
(MailCraft), shelly + cachy-update + cachyos-hello/-kernel-manager/-packageinstaller (sysup),
emudeck-bin + PrimeHack (Dolphin flatpak), rmpc + mpd + hand-installed cliamp (Dux Player; mpv stays as
its audio backend, launcher entry hidden by `scripts/.local/share/applications/mpv.desktop`), Bottles + the Battle.net umu prefix launcher (Steam).
Before adding an app, check nothing installed already covers its scope. (Dolphin file manager dropped
2026-11-10. Nautilus is the file manager everywhere since 2026-12-02 (unlisted: hard
dependency of `xdg-desktop-portal-gnome`): `inode/directory` + `x-directory/normal` default,
and `scripts/.local/share/dbus-1/services/org.freedesktop.FileManager1.service` (user dir beats
`/usr`) so "show in folder" opens it. Pickers: the GNOME portal delegates
FileChooser to Nautilus; a cold D-Bus start for a picker SEGVs it (GTK fallback picker), so
`config.kdl` starts `nautilus --gapplication-service` at login.
Dux Calendar (`dcal`) is the calendar: calendar mime types pinned in `mimeapps`,
`dsearch` + `dcal` in `[systemd].user`; Google account added with `dcal account add google`.)

`projects.toml` — `[[repo]]` entries (name + SSH URL) cloned into `~/Projects/` during the `clone_projects` bootstrap phase (missing ones only; without a repo-menu choice every entry only on profiles with feature `all-repos` (desktop, surface), elsewhere only `dots` (`default_repos`, 2026-12-08); local `[select] repos` limits which, and adds `owner/name` repos picked in the menu's repo list).
Optional `build = "<cmd>"` → plan `project-builds.list` (`name\tcmd`) →
`update_projects` (install phase + `--update`): `git pull --ff-only`, then runs
the command in the repo at lowest priority when HEAD differs from
`~/.local/state/dots/builds/<name>`. A dirty tree is skipped with a warning
(neither pulled nor built); a failed pull/build records `build:<name>` and
doesn't stamp. Software built from a git repo (dux-player) goes here, not `.install-scripts.list`.

`TODO.md` — pending work tracked in the repo (manual-confirm checklists for other-machine work, pending package migrations); `claude/.claude/open-todos.sh` (SessionStart hook) lists open `- [ ]` items grouped by `## ` section — put machine-specific items under a machine heading).

Package install priority: **pacman > flatpak > paru**. If a package is available in official Arch/CachyOS repos, prefer pacman. Flatpak over AUR when both exist. AUR only as last resort. Within AUR, `-bin` is fine (it updates through paru like
any AUR package; source builds only cost build time). Swapping an installed
package for its `-bin`/source twin usually needs no entry: `--ask=4` accepts
the conflict in the same transaction. Use `[paru].remove` only when the old
package must go first or doesn't declare the conflict. Never install a name on the malware blocklist: install aborts if any listed package
appears in `~/.local/share/aur-malware-check/data/campaigns/*/packages*.txt`
(refreshed each run; e.g. `alvr`, hijacked June 2026). Check new AUR names there first.

Package lists are TOML (`#` comments inside the arrays are fine):

| Where | Purpose |
|---|---|
| `packages.toml` `[paru].install` | Installed on every profile |
| `profiles/<name>.toml` `[paru].install` / `[flatpak].install` | Profile-only packages |
| `packages.toml` `[paru].remove` | Force-removed (`pacman -Rdd`) before install (conflict resolution) |
| `packages.toml` `[paru].drop` | Uninstalled only if nothing needs them: demoted (`-D --asdeps`) with the local removes, then `-Rns` of new orphans; never a package this machine installs (Hyprland/Sway, 2026-12-08) |
| `packages.toml` `[paru].keep` | Base system from the OS installer (base, firmware, ucode, bootloader, keyrings…): only known — never installed/removed, not reported unlisted, never offered by prune-unlisted |
| profile `[paru].drop` | Shared packages one profile doesn't want: left out of its install list and demoted/removed when unneeded (Plancia: `vesktop-bin`) |
| `packages.toml` `[paru].skip` | Skipped by install + audit even if listed above |
| `packages.toml` `[paru].hold` | Installed normally but excluded from automatic upgrades and rebuilds |
| `packages.toml` `[paru].pin` | `repo/name`: held from `-Syuu`, then `pacman -S --needed repo/name` (fixed source repo) |
| `packages.toml` `[flatpak].install` | Flatpak apps |
| `packages.toml` / profile `[systemd].enable` / `.user` | Units enabled by "Enable system services"; dropping one disables it next time (state: `~/.local/state/dots/managed-units`; first run disables nothing) |
| `packages.toml` / profile `[ufw].allow` | `sudo ufw allow <rule>` per entry (words split) in "Enable system services"; add-only, `ufw delete allow <rule>` to drop one |
| `packages.toml` `[npm].install` / `[uv].install` | Global npm / uv tools, installed if missing (install phase) |
| `~/.config/sysup/config.toml` | This machine's add/remove/declined/ignored (`sysup --pkg` or by hand) |
| `.dms-plugins.list` | DankMaterialShell plugins |
| `.install-scripts.list` | Scripts run during bootstrap |

## .gitignore policy

Ignore **secrets**, plus **artifacts that regenerate continuously**. Everything else is tracked so a fresh clone carries maximum config/state (machine-specific state, generated logs, themes, app settings all committed on purpose). Before adding an ignore entry, ask "is this a secret, or does it rewrite itself every session?"; if neither, default to tracking.

The second test is about **churn rate, not size** — a payload written once is fine to track however big, but anything an app rewrites on each launch grows history forever. Concretely: `vesktop/ExtensionCache/` (3MB of React DevTools, written once) is **tracked**, while VSCodium's Chromium caches (same order of size, rewritten every launch) are **ignored**. They reached 41.5MB of 60MB of history — 68% — and dirtied 24 files on every commit before being purged 2026-08-15.

Currently ignored (secrets audited 2026-06-21, no secrets found elsewhere):
- Credentials: `claude/.claude/.credentials.json`, `cave/.cave/agent/auth.json`
- Session/auth tokens: `cave/.cave/agent/sessions/`, `vesktop/.config/vesktop/sessionData/` (Discord token)
- VSCodium cookie/token/web-storage stores; `fish_history`; `Crashpad/` dirs (memory dumps)
- Continuously regenerated: `VSCodium/.config/VSCodium/{Cache,CachedData,CachedProfilesData,CachedExtensionVSIXs,GPUCache,DawnGraphiteCache,DawnWebGPUCache,Code Cache}/` — VSCodium rebuilds them on first start; `User/` keeps the real config
- Claude Code synced account skills: `claude/.claude/skills/synced/` — re-downloaded by Claude Code per account (UUID-keyed dirs)
- Non-secret exceptions kept ignored: `vesktop/.config/vesktop/Singleton*` (stale single-instance lock breaks launch), `vesktop/.config/vesktop/state.json` (window-bounds churn)

If tracked bloat is ever found again, the two-step fix is `git rm -r --cached` + ignore (stops growth), then `git filter-repo --invert-paths` to purge history. The second step rewrites every SHA and needs a force-push — **take a `git bundle create ... --all` backup first, and the other machine then needs `git fetch && git reset --hard origin/main`.**

**`.gitignore` does NOT support inline `#` comments after a path** — comments go on their own line.

## VM webapps

`windows/` is a standalone Docker Compose project, not a stow package. Launch via script:

```bash
start-windows   # starts Windows 11 VM, opens noVNC at http://localhost:8006
```

Opens Brave (`brave-origin --app`, own profile in `$XDG_RUNTIME_DIR`) at 75% of screen size (100% on Surface). Window size is machine-aware via `hostname` (start-windows, not the sysup profile).

**Windows storage**: VM disk lives at `/mnt/data/windows-vm-storage` (symlinked to `windows/storage`) — kept on the data partition to avoid filling root.

**Windows shared folder**: `~/Shared` on host is mounted into the VM via Samba. Inside Windows, map `\\host.lan\Data` as a network drive (This PC → Map network drive).

Stop Windows VM: `cd ~/Projects/dots/windows && docker compose down`

## sysup behaviour notes

- **Input and failure handling.** Package lists and installed-package queries
  must be read successfully before installation. Malware package matching reads
  definitions once per batch and fails if a required input cannot be read.
  A partial paru failure invalidates
  the installed-package index so retries query the actual installed state.
  Installer lists use a separate file descriptor, closed in child shells, so
  installers cannot consume subsequent commands. Installer stdin stays available.
- **Audit results.** Pacman database errors record failed results. Firmware
  refresh/query failures are reported separately; fwupdmgr exit 2 means successful
  execution with nothing to do. Independent checks continue, but the recap exits
  nonzero for failed checks. Update and bootstrap both show AUR failure details.
- **Automount paths.** Mount points must be absolute, without newlines, carriage
  returns or commas. Escape spaces, tabs and backslashes in fstab fields and
  preserve those escapes when writing bind entries. Ownership options use the
  selected user's actual UID/GID rather than assuming 1000.

- **Borrowed from aconfmgr/decman/metapac/dotbot/Lavender-Night (2026-10-27).**
  - *AUR update review* (`_review_aur_updates`, before every `_syuu`): paru has
    SkipReview, so each pending AUR update's `~/.cache/paru/clone/<base>` is
    fetched and `HEAD..@{u}` saved to `~/.local/state/dots/aur-review/<base>.diff`.
    Added lines matching `_AUR_REVIEW_RE` (curl/wget/base64/eval/`| sh`…) put
    the package in `_AUR_FLAGGED`, which `_syuu` adds to `--ignore` unless an
    interactive run confirms. Upgrading it by hand moves HEAD and clears it.
  - *AUR source keys* (`_import_aur_keys`): `validpgpkeys` from the updated
    `.SRCINFO` are imported into the USER keyring (`gpg --recv-keys`), which
    is what makepkg checks — `pacman-key` never covered it.
  - *Staged niri validation*: `_stow_niri_cfg` builds a temp mirror of
    `~/.config/niri` with the new links (includes resolve against link paths,
    verified) and runs `niri validate` first; invalid → links unchanged,
    `niri-config` recorded failed.
  - *Unticked packages are unlinked*: `_unstow_unticked` unstows packages
    recorded in `~/.local/state/dots/stowed-pkgs` that are no longer in
    `stow.list` (never niri). Root packages now `--restow`.
  - *Dead links*: `_prune_dead_links` removes broken links under `~/.config`
    (depth 3), `~/.local/bin`, `~/.local/share/applications` — only ones
    resolving into `$DOTS_DIR`.
  - *Pinned installers*: `@sh <url>` lines in `.install-scripts.list` run only
    if the script is byte-identical to the last run's copy
    (`~/.local/state/dots/installers/`); a change shows a diff, interactive
    asks, `--yes` skips. First run records it (trust on first use).
  - *Audit additions*: `check_modified_configs` (`pacman -Qii` `[modified]`
    backup files; warns only on files new since the last audit, baseline in
    `modified-configs.txt`), `check_dms_owner` (dms.service enabled AND a niri
    spawn), `check_logins` (gh token, SSH key, claude/codex/
    vesktop credentials — only for installed tools, local checks only).
    `sysup --actions lostfiles` runs `pacreport --unowned-files` (~1 min, report).
    `sysup --actions lynis` (2026-11-24): `sudo lynis audit system --quick`, report copied to
    `$STAMP_DIR/lynis-report.dat` (+ `lynis.log`); warnings → warn, prints hardening index + suggestion count.
    `check_lynis_age` (audit) = info line when that copy is over 90 days old.
  - *Preflight*: refuses to run as root; warns under 5 GiB free on `/`
    (`SYSUP_MIN_FREE_GB`); keeps an existing sudo ticket alive (`sudo -n -v`
    loop, terminal runs only, killed in `_cleanup`). `--update`/`--yes` in a terminal
    first ask for it once (`_sudo_prime`: sysup-style `==>` line + `sudo -v -p`, skipped when a ticket is valid): an unattended prompt mid-run timed
    out and failed the upgrade and paccache (2026-11-08). The ticket is per terminal and
    `_paru`'s pty is a new one, so each paru call asked again: after the password
    `_sudo_run_grant` installs `/etc/sudoers.d/zz-sysup-run` (`NOPASSWD: ALL` + `verifypw=any`: paru's SudoLoop runs `sudo -v`, which otherwise still asks, 2026-12-02; visudo-checked),
    `_cleanup` removes it, a `systemd-run` 6h timer covers a killed run (user choice 2026-11-27;
    a `timestamp_type=global` drop-in would need a second password). Sudo failures are named in
    the recap: `_syuu_fail_detail` reports paru's `sudo:` line, paccache warnings append
    `_sudo_cause` (`sudo -n true` fails = no ticket).
- **Skip-when-unchanged (2026-12-02).** `_unchanged_since STAMP PATH` (stamp newer than PATH):
  `check_rebuilds`/`check_python_rebuilds` skip while `/var/lib/pacman/local` (`SYSUP_PACMAN_LOCAL`)
  is unchanged since the last clean result (findings are never stamped; the `rebuild` action never
  skips); paccache skips while `/var/cache/pacman/pkg` (`SYSUP_PKG_CACHE`) is unchanged.
  `update_claude_plugins` runs at most once a day (stamp `claude-plugins`). `paru -Qua` runs once per
  run (`_load_pending_aur`, main shell). `_mark_done` is builtin and best effort.
- **Steam Big Picture off (2026-11-13).** `launchers` first runs
  `_steam_no_bigpicture`: `_vdf_set` writes `StartupMode "7"` (desktop UI) in
  `~/.steam/registry.vdf` HKCU (plus `GPUAccelWebViewsV3 "0"`: GPU web views made
  the Shift+Tab overlay lag, 2026-11-21) and `Controller_CheckGuideButton "0"` in each
  `localconfig.vdf`. Skipped while Steam runs (it rewrites both on exit).
- **aur_check systemd false positive (2026-11-24).** aur_check flags every
  `/etc/systemd` unit with `Restart=always` + `RestartSec=30`; OpenSnitch's packaged unit has both,
  so enabling it aborted every run. `check_aur_malware` treats exit 2 as clean only when the hits
  are all systemd hits and each passes `_benign_systemd_hit`: a link → `/usr/lib/systemd/…`
  (`SYSUP_UNIT_ROOT`), owned by a non-foreign package, not listed by `pacman -Qkk`.
- **Supply chain, from pasadoorian/Linux_Hacks (2026-11-10).** `check_aur_health`:
  one `paru -Sai` over `pacman -Qmq` (`_aur_info`); warns on maintainers in the
  aur-malware-check `accounts.json` files (aur_check ignores them), packages gone
  from the AUR, and maintainer changes (`_aur_maint_changes`, snapshot
  `$STAMP_DIR/aur-maintainers.tsv`: pkg, maintainer, installed version; a change
  warns until the package is rebuilt). Orphan/out-of-date = info lines.
  `_review_aur_updates` also flags pending updates whose maintainer changed.
  `_AUR_REVIEW_RE` includes `npm|pnpm|yarn|bun install/add/ci/i` + `npx` (the
  Atomic Arch vector). `check_package_files`: `sudo paccheck --sha256sum` at most
  every 60 days (stamp `paccheck`, report `$STAMP_DIR/paccheck.txt`; without a
  terminal or sudo ticket it waits). `check_secureboot_certs` (`linux-surface`,
  Secure Boot on): mokutil KEK/db lack the 2023 Microsoft CAs → warn.
  `check_cpu_vulns`: `/sys/devices/system/cpu/vulnerabilities/*` saying `Vulnerable`.
  `check_arch_audit` (2026-11-24): `arch-audit -u` = advisories with a fixed version →
  warn per package; the rest (`-q -q` minus fixable) = one info line. Offline → warn.
  `check_malware_scan` (2026-11-24): `clamscan -r -i` (nice/ionice) of `~/Downloads`,
  `~/Shared`, `/mnt/data/Downloads` (`SYSUP_SCAN_DIRS`) at most every 6 days (stamp
  `clamscan`, report `$STAMP_DIR/clamscan.txt`); FOUND → warn. No clamd; signatures from
  `clamav-freshclam-once.timer` ([systemd].enable). No signatures yet → waits, unstamped.
- **OpenSnitch removed (2026-12-02).** Its pop-ups were too noisy (user). `opensnitch` is in
  `[paru].remove`; UI spawn, `_opensnitch_defaults`, `_SNITCH_ALLOW` rules, rule export,
  `snitch-report` and the settings package are gone. `lynis` runs via `sysup --actions lynis`.
- **Wifi passwords (2026-11-27).** `sysup --actions wifi-export` / `wifi-import`
  (`scripts/.local/lib/sysup/wifi.sh`, loaded on use) sync NetworkManager wifi networks
  through one Bitwarden secure note `sysup wifi` (JSON list `ssid/key_mgmt/psk/hidden`);
  nothing secret in git. Export: local wins per SSID; import: the note wins, adds missing
  keyfiles (600, atomic) and changes only key-mgmt/psk of existing ones, then `nmcli connection
  reload`. Keyfiles are read/written as root by `sysup.py wifi-read|wifi-write` (`SYSUP_NM_DIR`
  override). Only open, `wpa-psk` and `sae`; 802.1x, WEP, hotspots and agent-held secrets are
  skipped. Needs `bitwarden-cli` + `bw login` once per machine; a locked vault is unlocked
  (terminal only) and locked again. Secrets go through pipes only, never argv
  (tests: `WifiSyncTests`, `WifiKeyfileTests`).
- **Graphical login (2026-12-08).** Plancia booted to a TTY. `_ensure_graphical_login` (end of
  `enable_services`): greetd → `display-manager.service` (`enable -f`, replaces another DM), `set-default
  graphical.target`, `setup_greeter` when `/etc/greetd/config.toml` has no `dms-greeter` command; warns
  when `wayland-sessions/niri.desktop` (or plasma with feature kde) is missing. `niri` itself is now in
  `[paru].install`. `_greeter_default_niri`: the DMS greeter preselects its remembered session
  (`/var/cache/dms-greeter/.local/state/memory.json`, `lastSessionId` + `userSessions.<user>`), else the
  first listed; a missing or removed one is pointed at `niri.desktop`, a remembered existing one stays.
  Overrides `SYSUP_ETC`/`SYSUP_SESSIONS`/`SYSUP_GREETER_CACHE` (tests: `GraphicalLoginTests`).
- **greetd config ownership (2026-11-28).** DMS's greeter autologin toggle (`greeterAutoLogin`,
  shared settings.json) `mv`s a user-owned 0600 temp file over `/etc/greetd/config.toml`; greetd runs
  as root, so that is a user→root path. `_greetd_config_owner` (start of `_system_hardening`)
  restores root:root 0644. Only the toggle writes `[initial_session]`; the setting alone doesn't.
  `fingerprint-delete` action: `fprintd-delete` only; `fingerprint-reset`: delete then `fprintd-enroll` (terminal only).
- **Guards added 2026-11-01 (Surface incidents).** `_warn_unfolded` (after each
  home package stows): warns when a target is a real dir instead of a folded
  link (stow then links file by file and new files never reach git; skips
  shared parents incl. `~/.config/systemd/user`). `check_pacnew` snapshots
  `pacman.conf` + `/etc/pacman.d/*mirrorlist` before `pacdiff` and restores
  one if the merge dropped a `[repo]` section or every `Server` line (an `o`
  overwrite had removed the CachyOS repos). `check_surface_kernel` (audit,
  `linux-surface` feature) warns when the booted kernel isn't linux-surface.
- **Post-install checklist removed (2026-11-01).** `print_manual_steps` /
  `manual-steps` are gone; its steps 1–7 are one-time actions (`sysup --status`): `git-identity` (only if unset; defaults Viridjan / noreply),
  `ssh-key` (ssh-keygen if missing, `gh ssh-key add` if not on GitHub),
  `fingerprint`, `bitwarden` (logged in = `global_account_activeAccountId` in
  `~/.config/Bitwarden/data.json`; else opens the app), `yubikey-pin`,
  `surface-secureboot` (feature `linux-surface`; only with Secure Boot on:
  installs `linux-surface-secureboot-mok`). Each is ok when already done, and
  warns (so it is not stamped) when it needs a terminal or a device. The DMS
  init step is covered by stow-symlinks + dms-import; Open Notebook (removed 2026-11-24),
  gamescope and maintenance hints were dropped.
- **`vjsurface`** (2026-11-01, Surface only: profile `surface` or DMI "Surface"):
  separate script, run before or after sysup (waits out sysup's flock).
  Idempotent steps — pacman.conf/mirrorlists restored from `.bak` if they lost
  repos/servers; linux-surface + headers + iptsd installed; `GRUB_TOP_LEVEL`
  → linux-surface (CachyOS pins linux-cachyos) + `grub-mkconfig` only on
  change; iptsd running on the surface kernel; refolds stow-split packages
  (moves the real dir aside, restows, copies untracked files back; skips on a
  clash or a running Claude). Never aborts, always exits 0, prints a summary.
  Paths overridable (`VJS_*`) for `tests/test_vjsurface.py`.
- **Post-run fixes + update check (2026-11-07).** Problems with a known fix are
  queued (`_queue_fix kind payload`) and offered one by one after the recap by
  `_offer_fixes` (terminal stdin only; never `--yes`, timer, or an
  aborted run): stow conflict (identical → link; differs → diff, repo/live wins,
  backups in `$STAMP_DIR/fix-backup-*`), unlisted package (`sysup.py add`
  shared|profile|local|ignore, or uninstall), install conflict (`_conflict_names`
  → `-Rdd` + retry), failed AUR build (log in `$STAMP_DIR/paru-fail.log`,
  retry), pending pacnew, orphans. With more than one unlisted package queued, the first prompt offers `[i]gnore all` (local `[ignored]`, 2026-12-08). Exit status is unchanged by fixes. New kind =
  `_fix_<kind>` + a `_queue_fix` call; prompts inside a `while read` loop must
  read the loop from another fd. Before any run with a terminal,
  `_check_repo_current` fetches — bare `sysup` (menu) does it before the menu opens (`_menu_main`), then exports `SYSUP_SELF_UPDATED` so menu runs skip it; if behind upstream it pulls without asking (`--ff-only`; diverged → `pull --rebase --autostash`, with a fallback git identity on a fresh machine (2026-12-08, Plancia's pull asked for a merge); a conflict aborts the rebase, warns and continues)
  + `exec` relaunch (before the lock; `SYSUP_SELF_UPDATED` stops loops).
- **Failing mirror (2026-11-16).** A mirror that answers a missing file with an HTML
  error page aborts the transaction (`Maximum file size exceeded` on a `.sig`) instead of
  falling through. `_drop_failed_mirrors` (in `_syuu` and `_install_list`) comments out each
  host named in `failed retrieving file … from HOST` in `/etc/pacman.d/*mirrorlist` (never a
  list's last `Server`) and retries once; the next mirror ranking rewrites the lists.
- **Held packages.** `[paru].hold` (packages.toml) excludes named packages from system
  upgrades (including retries) and both rebuild paths. First installation is
  unchanged. Audit and update runs warn about pending held AUR updates with
  review and manual upgrade commands.
- **Pinned repo packages (2026-11-13).** `[paru].pin` entries are `repo/name` →
  plan `paru-pin.list`. The name joins the holds (`--ignore` on `-Syuu`, rebuilds),
  then `_sync_pinned` (end of `_upgrade_system`) runs `sudo pacman -S --needed
  --noconfirm repo/name`, replacing a build from another repo. Nothing pinned now; `extra/go` was
  (2026-11-13 → 11-24): cachyos-v3 `go 1.27.4-2` shipped an x86-64-v4 binary ("can only
  be run on AMD64 processors with v4 microarchitecture support"); `1.27.4-3` runs on v3.
- **Menu (2026-11-08).** Bare `sysup` with stdin+stdout on a TTY and `fzf`
  installed runs `_menu`; otherwise help (timer, pipes, tests). `_menu` loops:
  main screen (2026-12-09: no "…"; ">" marks a submenu; unlisted apps only via the update) Upgrade + install + clean / check / Dotfiles > / Repositories > / Profile and setup > / preview plan / Advanced actions > / first run / `[x] adopt` `[ ] clean` (q or Esc quits;
  no search line: `_MENU_FZF` = `--no-input --bind=q:abort`, 2026-11-25);
  first run (`_first_run_ids`) = `--actions sources,install,dotfiles,services,repos` (`dotfiles` = the
  phase, accepted by `--actions` though not in `MENU_ORDER`; also the menu's Dotfiles → Apply row)
  + every one-time action whose `[once]` state is "never run" (feature-gated). 2026-12-06: `--first-run`
  starts with `_first_run_setup` (numbered profile picker from `sysup.py profiles`, KDE y/N → `sysup.py
  feature`; moved here from install.sh). It stamps `first_run = "in-progress"` first and the date
  (`sysup.py first-run done`) only when nothing failed (2026-12-09); an in-progress one is resumed from the
  menu's "First run or resume setup" row without asking the profile again. While `_first_run_pending` (`sysup.py first-run`: no stamp and no dated `[once]`
  entry — dated entries = machine set up before the stamp existed), bare `sysup` in a terminal runs it
  instead of the menu (checked before the menu/help branch); the menu shows the
  first-run row only while pending;
  repos (`_menu_repos`, 2026-11-26) = `sysup.py repos`: projects.toml entries + the `github`
  account's non-archived repos (`gh repo list`), current `[select] repos` pre-marked (fzf `load:pos(N)+toggle`;
  no selection = all of projects.toml + already-cloned account repos); Save → `sysup.py select-repos`
  (account repos stored as `owner/name`, `write_plan` turns them into `git@github.com:owner/name.git`)
  then `--actions repos` (`clone_projects`). Save also stores every listed repo as `[select] repos_seen`:
  a repo not in it (added to projects.toml or the account later) starts marked, and a new projects.toml
  entry is cloned by `sources`/`repos` without a menu visit (new account repos need the menu: the plan
  never calls gh). Unmarking never deletes a clone. Profile screen
  (`_menu_profile`): status + change the GitHub account (`sysup.py account NAME`).
  Both pickers share `_menu_pick` (grouped multi-select, header-skipping cursor).
  each choice runs as a child `bash sysup <args>` (`_menu_run`: own lock, recap,
  self-update); sysup then exits with that run's status (no return to the menu,
  2026-11-10). Status waits for a keypress, then back. Sub-screens: q/Esc = back.
  `_menu_actions` is `fzf --multi` (grouped by `GROUPS`, cursor moves skip group headers; Enter marks, the top
  `▶ Run` row or Ctrl-R runs) over `sysup.py menu "${MENU_ORDER[@]}"`
  (feature-gated one-time actions hidden, `[once]` state shown).
  The option rows toggle `--adopt` / `--clean` in place (cursor stays, `start:pos`), added
  to every later run until the menu quits. `--dry-run` was removed 2026-11-14
  (static preview, didn't cover `--actions` or list upgrades). `MENU_ORDER` (top-level array) is the only action ID list:
  `--actions` validates against it, fish completion reads it. Labels and
  descriptions live in `ACTIONS` in `sysup.py`; a test fails when an ID lacks
  an entry. `ONCE` is the list of one-time IDs.
- **Dotset backups (2026-11-08).** `_backup_dotset head|work|live-dms`: local
  tags `backup/<set>/1` (newest) and `/2` on snapshot commits (temp
  `GIT_INDEX_FILE` + `commit-tree`, so branch/index/tree are untouched;
  ignored files excluded). `head` before git export (last saved commit),
  `work` before deploy and restore, `live-dms` (working tree + live DMS kdl)
  before dms-import. Rotates only when the set's subtree changed. Never
  pushed (commit-tree skips the secret-scan hook). `--restore 1|2`:
  `git restore --source` of the set, working tree only. Tests:
  `tests/test_sysup_backup.py` (real temp git repo).
- **DMS restart (2026-11-08).** `_upgrade_system` snapshots `pacman -Q
  dux-shell dux-gop quickshell` before `_syuu` and restarts `dms.service`
  (only if active) when any changed, also after a partial failure; new DMS
  plugins restart it too.
- **Claude plugins.** `setup_claude` installs caveman, superpowers, ponytail,
  understand-anything (marketplace `Egonex-AI/Understand-Anything`);
  `update_claude_plugins` (install phase + `--update`) refreshes marketplaces
  and updates every user-scope plugin except `*@builtin` (they ship with Claude Code;
  `plugin update` answers "not found", 2026-11-27).
- **Audit list.** `AUDIT_CHECKS` is the one list `phase_audit` and `--check`
  run (`_run_audit_checks`). `phase_audit` also runs `check_flatpak_orphans`
  (uninstalls runtimes); `--check` stays report-only. `--check` saves its
  results (`name\tstate` + `@warnings\tN`) to `$STAMP_DIR/last-check.tsv`;
  `sysup --status` shows it (`last_check` in sysup.py).
- **Weekly check timer.** Dotset package `systemd-user` ships
  `sysup-check.{service,timer}` (weekly, Persistent, nice/idle);
  `packages.toml` `[systemd].user` enables the timer. On failure it calls
  `notify-send`. The service sets `SYSUP_LOCK_WAIT=7200`: `_init_runtime` then
  `flock -w`s instead of dying on a held lock (2026-12-08: a check started with an --update
  skipped its week). `AUDIT_CHECKS` runs `check_aur_malware_report` (`_MALWARE_SOFT`): its
  `_malware_fail` records `aur-malware` failed and returns; the update/bootstrap gates still `die`.
- **Provider names (2026-10-31).** `pacman -Qq X` answers for a package that
  *provides* X (`vectorcraft` → `vectorcraft-bin`, `wine` → `wine-cachyos`), so
  `_remove_conflicts`/`_demote_packages` compare the printed name to X before
  acting; otherwise `-Rdd X` fails with "target not found". Same day CachyOS
  renamed DMS: `dms-shell` → `dux-shell`, `dgop` → `dux-gop` (same `dms` binary
  and `dms.service`); listing the old name made the install phase fail on the
  conflict. Lutris stays in `[paru].remove`: nothing uses it.
- **Offline gate (2026-12-04).** `_wait_online` (`getent hosts archlinux.org github.com`, 6 tries
  10 s apart: `SYSUP_NET_TRIES`/`SYSUP_NET_WAIT`, result cached per run) runs before update()'s
  malware pull + mirror ranking, at the top of `install_all` and `phase_sources` (offline,
  `reset_keyrings` would wipe the keyring with no re-import), and as the last condition of
  bootstrap's malware gate (it dies without fresh definitions). Offline → one `network` failure
  (`offline (DNS): skipped …`), only `clean_caches` runs. Tests mock `getent` (fixture default: online).
- **`--update` = install action (2026-11-24).** `update()` = `check_aur_malware`,
  `refresh_mirrors`, `install_all` (the `install` action), `check_held_updates`,
  `check_flatpak_orphans`. So newly listed packages and conflict replacements land in
  `--update`; `system_update`/`flatpak_update`/`phase_update` were deleted.
  `_remove_orphans` (2026-12-06: orphans broke upgrades on stale machines; never protected or
  `known-packages.list` names; shared with the audit and the post-run fix), `_remove_conflicts`
  (installed `[paru].remove` entries only) + `_demote_packages` run inside `_upgrade_system`, before `_syuu`. A package the machine installs is never in
  `paru-remove.list` (`resolve` drops it): brightnessctl was in the shared remove list
  and the Surface profile, so each run removed it. The old hardcoded
  `_swap_pkg libreoffice` is gone.
- **Automount lives in `scripts/.local/lib/sysup/automount.sh`**, sourced on
  first call by the `automount_disks` stub (path `$SYSUP_LIB/automount.sh`, from the resolved
  script path: the relative `${BASH_SOURCE%/*}` broke `bash sysup` run in its own dir, 2026-12-08). Tests that need
  `_fstab_escape` first `source "$_AUTOMOUNT_LIB"`.
- **DMS and Git actions.** One `dms-import` entry applies the seven repository
  overrides including colors. It does not pull Git or deploy links. `export`
  saves live DMS settings except colors. Git export follows it and precedes
  Stow and DMS import. It requires interactive staging, diff review, commit-message
  entry and push confirmation; normal hooks stay enabled and local commits survive
  push failures. Nothing commits or pushes without that confirmation. Configuration-link
  deployment starts selected; adoption requires explicit `--adopt`. Noninteractive
  `--yes` retains the legacy dotfiles phase (deploy and DMS import).
- **Ollama (2026-10-30).** Desktop only (`ollama-model` feature); the Surface runs no Ollama (decided 2026-11-10). `setup_ollama` pulls `qwen3.5` (`models=` array; DeepSeek
  and the `dsh` harness were removed the same day at user request). `limits.conf`: `CPUQuota=800%` (8 of 16 threads), `MemoryHigh=60%` — user
  rejected `MemoryMax` because it OOM-kills — `HSA_CU_MASK=0:0-23` (24 of 40 CUs = 60% GPU
  compute, unverified with ollama's bundled ROCm), `OLLAMA_KEEP_ALIVE=1m`).
  ollama 0.40 IGNORES `OLLAMA_GPU_OVERHEAD` and `OLLAMA_MAX_LOADED_MODELS`
  (verified 2026-10-30: two runners, 11.7/12 GB VRAM, qwen warm-up hung), so
  the only VRAM cap is per model: `scripts/.local/share/ollama/qwen3.5.Modelfile`
  (`num_gpu 24`, ≤5 GB VRAM, ~33/67 CPU/GPU, ~14 vs 55 tok/s — the user chose the cap after
  trying both; no SYSTEM prompt). LightRAG uses this capped `qwen3.5` too (2026-11-08: the
  uncapped `qwen3.5-full` it used before was dropped at user request; indexing is ~4× slower). `setup_ollama` rebuilds every `<name>.Modelfile`
  as model `<name>` after the pulls. The drop-in dir is a folded link,
  so edits need a daemon-reload: `_reload_ollama` (in `deploy_dotfiles`) checks
  `NeedDaemonReload` and try-restarts the service.
  `update_ollama` (install phase + `--update`, silent without the feature or a
  running service) re-runs `setup_ollama`, so tags stay current.
- **Brave policy package (`brave/`, added 2026-10-11).** Stowed to `/` by the
  same root-target loop as `ollama` in `deploy_dotfiles`. It sets
  `LoopbackNetworkAllowedForUrls: ["https://discord.com"]` so Discord invite
  pages opened in Brave can hand the invite to Vesktop's arRPC on
  `127.0.0.1:6463` without a permission prompt. Brave's `Preferences` file is
  not tracked (rewritten every session), so policy is the only declarative
  route. Side effect: Brave shows "Managed by your organisation". Policy name
  and `/etc/brave/policies` path were read from the `brave-origin-bin` binary.
  Confirmed on the desktop 2026-10-11: `brave://policy` shows the policy with
  status OK, and invite links now open the join dialog in Vesktop.
  The same file (`discord-loopback.json`) also forces spell check on with
  `SpellcheckLanguage: ["en-GB", "it"]` (2026-11-10), and `EnableMediaRouter: false` (2026-11-24: no
  Cast; stops its SSDP discovery to 239.255.255.250:1900, which OpenSnitch flagged).
  `ExtensionInstallBlocklist`: 1clickVPN (`fcfhplploccackoneaefokcmbjfbkenj`, free VPN extension with
  proxy + all-site webRequest, found via OpenSnitch 2026-11-24); a blocklisted installed extension is disabled.
- **Italian spell check (2026-11-10).** `hunspell-it/en_gb/en_us` in `[paru].install`
  (wordcraft, enchant/GTK apps read `/usr/share/hunspell`; qt6-webengine's pacman
  hook converts them to `.bdic` in `/usr/share/qt6/qtwebengine_dictionaries` for Whatsie).
  Per-app language lists: Brave policy and Vesktop `spellCheckLanguages` (tracked); Joplin
  `spellChecker.languages`, Whatsie `[spellcheck] languages=en_GB, it_IT` in
  `~/.config/org.keshavnrj.ubuntu/WhatSie.conf` and Telegram (Settings → Advanced → Manage
  dictionaries; encrypted `tdata`, not scriptable) are per machine.
- **Single instance.** An flock on `~/.local/state/dots/sysup.lock` is taken
  *before* log rotation; a second run exits with a message. `--help` skips
  runtime init entirely (no lock, no log rotation, no stamps). Main execution is guarded by a
  `BASH_SOURCE` check so tests can source the file for its functions.
- **Stow: the repo wins (2026-12-08, user).** A conflicting live file is moved to
  `$STAMP_DIR/stow-replaced-<time>/<pkg>/` by `_stow_repo_wins` and the package restowed; only
  links pointing outside the repo ("not owned by stow") go the same way (`_repo_wins_paths`). A package
  left unfolded (real dir) is refolded by `_refold` (from `_warn_unfolded`): unstow, dir to the backup,
  restow, `cp -an` the non-repo files back (they land in the repo dir); never `.claude`.
  On a folded ~/.claude this replaces newer live memory files too (backup kept).
- **Stow no longer uses `--adopt` by default.** Remaining conflicts are reported and left
  untouched; `--adopt` opts in and backs both live and repository versions up to
  unique `~/.local/state/dots/adopt-backup-<ts>-<suffix>/` directories first.
  Backup failures or unknown Stow conflict formats cancel adoption. Both
  conflict wordings are parsed: Stow 2.4 (`cannot stow X over existing target
  T since neither a link nor a directory…`) and Stow 2.3 on the Ubuntu CI
  runner (`existing target is neither a link nor a directory: T`). See docs/sysup.md.
  Common packages use a single `stow --restow` invocation per package, not
  separate unstow/install calls. Stow checks the full plan before executing it,
  so a conflict preserves that package's working links. Do not restore the
  blanket `stow -D` loop: it removed links before discovering conflicts.
- **Cache cleanup keeps the AUR sources of installed packages.** `~/.cache/paru/clone`
  holds the checkouts paru reuses and `_review_aur_updates` diffs against.
  `clean_caches` also deletes `${CLAUDE_CONFIG_DIR:-~/.claude}/skills/.trash` (Claude Code's removed
  skills; on a folded ~/.claude it showed up untracked in the repo, 2026-12-04).
  `_prune_aur_clones` (every `clean_caches`) deletes clone dirs none of whose
  `.SRCINFO` pkgnames (dir name if none) is installed — e.g. unsloth's 823 MB,
  2026-11-14. `--clean` (renamed from `--clean-aggressive`) wipes paru/yay caches.
  Failed cleanup commands record `cache-cleanup` as failed and suppress the
  success message. Independent work can continue; the final recap returns
  nonzero. Both paccache operations are attempted even if the first fails.
- **Installer pipelines use `bash -o pipefail -c`.** Child shells do not
  inherit pipefail. Without it, a failed download piped into an empty successful
  installer was reported as done. Each installer outcome is recorded.
- **Running-kernel protection uses package ownership.** `manage_kernels` asks
  `pacman -Qoq /usr/lib/modules/$(uname -r)/vmlinuz` for the owning package.
  Comparing `uname -r` with `pacman -Q` version text is invalid: their formats
  differ. Removal is refused if ownership is unknown or matches the requested
  package. An upgrade may remove the old module tree; reboot before retrying.
- **Audit-dependent actions live in one table** (`AUDIT_ACTIONS`, top of the
  file) mapping checklist name → flag var. `_enable_audit_action` sets the flag
  *and* un-skips the audit phase, so an action can't be selected into a phase
  that never runs. Add new ones there only — the checklist and the CLI flag
  both read from it.
- **A failed `paru -Syuu` names its cause in the recap.** `_syuu` tees both the
  first attempt *and* the untrusted-key retry (the retry used to run unlogged, so
  its failure reported nothing), then `_syuu_fail_detail` pulls
  `error: packages failed to build: <pkgs>` out of the log into
  `SYUU_FAIL_DETAIL` — falling back to the last `error:` line when no package
  failed to build. `install_all` folds that into both the `full-upgrade` recap
  note and the `warn`, so one broken AUR package is visible at the end instead of
  buried in 2000 lines of upgrade output.
- **AUR build-time estimate.** `_aur_estimate_text` is printed by
  `_estimate_aur_builds` before each `_syuu`. It sums past build durations for pending `paru -Qua` upgrades (holds excluded)
  and names packages with no history. `_syuu` runs paru with `LC_TIME=C` so
  makepkg's `%c` timestamps parse; `_record_build_times` stores the first
  `Making package` → `Finished making` span per package (latest wins) as
  `aur:<pkg>` in the repo's `build-times.tsv`, including from failed runs.
  `_install_list` / the flatpak loop also record `@pacman-per-pkg` /
  `@flatpak-per-pkg` (one average per call). Commit the file to share history.
- **Unlisted/unused apps** (`check_unused_apps` → `sysup.py unused PLANDIR [DAYS]`)
  warns, never removes. Bulk cleanup = action `prune-unlisted` (2026-12-08, Plancia; since 2026-12-09 also the end of an
interactive `--update`: `_prune_after_update`, after the recap, only with a terminal + fzf, not `--yes`/timer, silent when nothing is unlisted): `sysup.py unlisted`
  rows in `_menu_pick`, nothing pre-marked (2026-12-09, user), `_SYSTEM_PKG_RE` matches in their own group, protected skipped; marked paru →
  `_demote_packages` (temp plan dir), flatpak → uninstall; unmarked stay unlisted (offered again; ignoring = `sysup --pkg ignore` or the post-run fix). Unlisted = every explicit package/flatpak
  in no plan list (incl. remove/demote/`ignore.list`); idle = only apps with a
  visible launcher. Usage = DMS's `~/.local/state/DankMaterialShell/appusage.json`
  (launcher) + `wellbeing/db` (focused seconds per window app_id, BoltDB read
  by regex). Root is `noatime`, so file access times are useless. Idle verdicts
  wait until wellbeing has DAYS (60) of history (began 2026-10-24); terminal apps
  are never judged idle.
- **Builds run at the lowest priority.** Every building `paru` call goes
  through `_paru` (`nice` to an absolute 19 + `ionice -c 3`). Shells from
  alacritty inherit ananicy-cpp's nice −4, so an unwrapped AUR build (rustc on
  all cores) outranked games — MTG Arena lagged during an update (2026-10-21).
  Use `_paru` for any new build call; plain `nice -n 19` is relative (→ 15).
  With a terminal, `_paru` runs paru in a pty (`script -qefc`, `SHELL=/bin/bash`) so
  pacman draws progress bars/colour despite the log tee (2026-11-24). Logs then hold
  ANSI codes and `\r` redraws: `_paru_log LOG args…` tees and `_clean_log`s before any
  grep (`_syuu_fail_detail`, build times, mirrors, conflicts); `_cleanup` cleans the
  main log. Ctrl-C in a pty build goes to paru only, recorded as a failure.
- **Exit status is meaningful.** Phases record ok/fail/skip; `print_recap`
  prints the table and returns non-zero if anything failed. Same layout for every
  command (2026-12-07): rows without `phase:`/`action:` prefixes, unselected phases
  omitted, a phase row only when the phase recorded nothing itself, then one
  `N ok · N skipped · N failed · N warnings` line and the warnings. Unexpected phase
  failures abort and print a recap through the runtime ERR trap. Never wrap
  the phase invocation in `if` or `||`: that disables errexit for the whole
  call tree, allowing failed keyring operations to be stamped successful.
  Recoverable failures must be handled and recorded at their call sites.

New regressions should fail against the pre-fix script (`SYSUP_SCRIPT`
pointing at `git show HEAD:scripts/.local/bin/sysup`). Keep system-changing
commands mocked and fixtures temporary.

## sysup bootstrap phases

Phases use stamps in `~/.local/state/dots/` — heavy phases skip automatically if run recently: keyrings within 48h, mirror ranking within 30 days. A mirror run that fails on both arch and CachyOS is not stamped, so it retries next run.

The keyrings phase wipes `/etc/pacman.d/gnupg/`, so every third-party pacman repo key must be listed in `_REPO_KEYS` (repo name → key ID): `reset_keyrings` re-imports them all right after the wipe. Each key (CachyOS `F3B607488DB35A47` + `_REPO_KEYS`) goes through `_trust_key`: populated keys are only lsigned, missing ones tried on keyserver.ubuntu.com, keys.openpgp.org, pgp.mit.edu; a failure records `keyrings` failed, the run continues and is not stamped (2026-12-08, Plancia: a keyserver outage aborted sources). Both `_syy` (mirror database sync) and `_syuu` (system upgrade) attempt one recovery for "unknown trust" using that map; a package name without a mapped key (the `-Syuu` case) gets `pacman-key --populate` + `_trust_key` on every known key (2026-12-09).

```
sources → install → dotfiles → configure → audit
```

| Phase | Contains |
|---|---|
| `sources` | install paru, reset keyrings, surface repo, rank mirrors (flathub remote: install; repos: repos action) |
| `install` | conflict removal, demotions, disk check, AUR review, full upgrade, install pacman/flatpak/AUR packages, flatpak update, npm/uv tools, cache cleanup |
| `dotfiles` | stow symlinks, DMS config import |
| `configure` | system services, snapper, keyboard, greeter, keyring-pam (user-prompted); DMS plugins, install scripts, fish, claude, VMs (first-run prompted) |
| `audit` | (`AUDIT_CHECKS`) orphan packages, unlisted/unused apps (report only), flatpak cleanup, rebuild check, pacnew files, modified configs, DMS owner, logins, firmware updates, AUR malware + health, pacman db, Secure Boot certs (surface), CPU vulns, arch-audit advisories, ClamAV scan (weekly), package files (60 days) |

Bare `sysup` opens the menu in a terminal (help otherwise); `--help` lists the action IDs.
`--yes` runs the legacy full bootstrap, `--update` and `--check` stay direct.

## Shell script linting

`.githooks/pre-commit` first blocks staged secrets (token/key patterns and
paths like `auth.json`, `.credentials.json`, `id_ed25519`; it scans the staged
blob and prints only a 6-char prefix), then runs `shellcheck -S error` on staged
shell scripts and blocks the commit on errors. `.github/workflows/test.yml` runs
the unittest suite + shellcheck on every push. Fish completions for `sysup`
(`--actions` IDs read live from `MENU_ORDER`) live in the fish package. It selects files by **shebang, not path**, so non-shell files
(Python, KDL, binaries) are never scanned. It no-ops when shellcheck is absent, so a fresh clone can still commit.

`deploy_dotfiles` runs `git config core.hooksPath .githooks`, so a clone self-registers.
To register by hand: `git -C ~/Projects/dots config core.hooksPath .githooks`

Gotchas when linting these scripts:

- **`< <(…)` inherits the ERR trap** (`set -E`): a grep there that matches nothing
  fires the trap, whose recap lands in the pipe as data. End such greps in `|| true`.
- **A comment line starting with `# shellcheck ` parses as a directive.** It caused
  SC1072/SC1073 and made shellcheck skip all 1840 lines of `sysup` while still
  looking like it ran. If output is only SC1072/SC1073, nothing was checked.
- `sysup` carries a file-level `# shellcheck disable=SC2015` with justification: all
  ~28 sites are the `cmd && ok "..." || warn "..."` logging idiom where the middle
  command is a plain `echo`.
- The scripts are `set -euo pipefail`, so `var=$(cmd)` **exits before** any `rc=$?` or
  error branch below it. Where the failure is the signal (`pacman -Dk`, `aur_check`),
  guard with `|| true` or `|| rc=$?` — otherwise the handling code is unreachable.
- `warn()` only captures its own `$*` into the `WARNINGS[]` recap array — anything
  `echo`'d on a separate line after it is printed live but silently dropped from the
  end-of-run summary. Fold detail into the `warn` call itself (`warn "... : $detail"`),
  don't `warn` a header then `echo` the payload.
- `checkrebuild`'s output is `<repo>\tpkgname` per line (`repo` is `foreign` for
  AUR-installed packages). `check_rebuilds` extracts column 2 with
  `awk -F'\t' '{print $2}'` — don't flatten the raw line into the package list, the
  first column isn't a valid pacman target.

## Claude Code statusline

`~/.claude/statusline.sh` aggregates the segment scripts (row 1: caveman, ponytail, model; row 2: dir+topic) and
gives each its own copy of stdin — piping them in sequence lets the first consume the
input and starve the rest.

It **globs the plugin paths at runtime**, because the cache dirs carry version hashes
(`caveman/25d22f864ad6`, `ponytail/4.7.0`). So `settings.json` stays a static committed
one-liner and nothing needs regenerating after a plugin update. `setup_claude`
deliberately contains no statusline wiring. Add a segment by adding one line to
`statusline.sh`.

`topic-statusline.sh` parses transcript JSONL with jq, keeping the latest
nonempty manual title ahead of automatic titles regardless of record order.
Malformed/incomplete lines are skipped. Directory abbreviation applies only to
`$HOME` itself and paths below it, never a sibling sharing the same prefix.

## npm global prefix

Set to `~/.local` so global installs don't require sudo:

```bash
npm config set prefix ~/.local
```

Binaries land in `~/.local/bin/` (already in PATH). Required for `caveman-code` and any other global npm tools installed by `sysup`.
`_ensure_npm_prefix` sets it before any npm install (2026-10-31: the Surface was
still on the `/usr` default, so `claude-auto-retry` failed EACCES behind hidden output).
Failed npm/uv installs now print their output tail and put the last line in the recap.

## Current key values (as of last sync)

| Setting | Value | Source |
|---|---|---|
| Display mode (desktop) | 3440x1440@165, VRR off entirely | cfg/display.kdl (native monitor mode; refresh rate was never the trigger — VRR was: this monitor flickers/luminosity-pulses under VRR, even on-demand, see file header comment, 2026-08-25) |
| Gaps | 4px | dms/layout.kdl (auto-generated; user deliberately kept this over cfg/layout.kdl's 13px, 2026-08-24) |
| Focus-ring width | 2px | dms/layout.kdl |
| Focus-ring color | #d0bcff (Material You purple) | dms/colors.kdl (DMS-generated; green #4caf50 override was lost 2026-06-17 to the dms_export bug, kept purple by choice 2026-08-25) |
| Border width | 2px | dms/layout.kdl |
| Corner radius | 12px | dms/layout.kdl + dms/alttab.kdl |
| Shadow | on; softness 30, spread 5, offset x=0 y=5 | config.kdl (inline `layout{}`) — its `color "#0007"` is overridden, see next row |
| Shadow color | #00000070 | dms/colors.kdl (DMS-generated) — `layout` blocks merge across includes with later winning, so this beats config.kdl's inline `#0007` |
| Keyboard layout | us intl | cfg/input.kdl (vj_desktop/surface pkg; restored 2026-08-24 — was silently inert before) |
| Screenshot path | ~/Pictures/Screenshots/ | config.kdl (inline `screenshot-path`) |
| Terminal keybind | ⌘⏎ | dms/binds.kdl |
| App keybinds | none since 2026-12-08 (user: only ⌘⏎ terminal launches an app; was ⌘⌥B/S/D/W/T/M — `nirius focus-or-spawn` (jump to open window, else launch; 2026-10-28)) | dms/binds.kdl |
| App launcher keybind | ⌘Space → `launcher-ws` (records the focused workspace, then `dms ipc call spotlight toggle`) | dms/binds.kdl |
| Overview keybind | ⌘D | dms/binds.kdl |
| Power menu keybind | ⌘X | dms/binds.kdl |
| Lock screen keybind | ⌘⌥L | dms/binds.kdl |
| Fullscreen keybind | ⌘⇧F (game-friendly); ⌘F = maximize-column | dms/binds.kdl |
| Media keys (Play/Pause/Next/Prev) | `playerctl --player=spotify` (bypasses DMS's generic mpris picker so it doesn't hand control to Brave/other players) | dms/binds.kdl |
| Keybinds cheatsheet | ⌘G | dms/binds.kdl |
| Toggle bar | ⌘⇧Space | dms/binds.kdl |
| Mirror screen (projector) | ⌘P or XF86Display → `mirror-screen` (2026-12-10): `wl-mirror` of the eDP output (else the focused one), moved full screen to the other output by window id; again = stop. Also launcher entry "Mirror screen". Automatic (2026-12-11, user): `mirror-screen --watch` (shared `[autostart]`) polls `niri msg -j outputs` every 2 s; 1→2+ outputs (also at login) starts it, back to 1 kills wl-mirror | dms/binds.kdl, scripts |
| Workspace-previous keybind | ⌘⇥ (Tab) | dms/binds.kdl (ported from the deleted cfg/keybinds.kdl, 2026-08-24) |

DMS actions from keybinds spawn `dms ipc call <target> <fn>` — the `call` subcommand is required (e.g. `dms ipc call powermenu toggle`, `dms ipc call lock lock`). Omitting `call` silently no-ops.

DMS bar and settings-panel state live in `~/.config/DankMaterialShell/settings.json` (stow-symlinked, `DankMaterialShell` package) — e.g. `barConfigs[0].enabled` toggles the top bar (bound to Mod+Shift+Space, so this shouldn't need hand-editing again — see below). `dms ipc call settings set <key> <value>` only supports scalar top-level keys (`SETTINGS_SET_FAILURE`/`Setting Objects and Arrays not supported` for anything nested); array/object fields like `barConfigs` must be hand-edited in `settings.json` directly. Stop `systemctl --user stop dms.service` before editing, then start it again — editing live risks the running shell overwriting your edit on its own next write.

The `bar` IPC target's `selector` arg is a type keyword, not the target itself: it must be literally `"id"`, `"name"`, or `"index"`, with the actual match value as the next arg (e.g. `dms ipc call bar toggle "id" "default"` — passing an output name like `"DP-1"` as the selector gives `BAR_INVALID_SELECTOR`).

**A duplicate keybind anywhere in the included KDL tree makes `niri msg action load-config-file` fail *silently from the user's perspective*** — niri rejects the whole reload and keeps running the last-good config, with zero indication in-session; the only trace is a KDL parse error in `journalctl --user -b 0` (search for `niri[<pid>]`). A newly-added bind that "does nothing" after a reload is more likely this than a broken IPC call — check the journal for `error parsing KDL` / `duplicate keybind` before assuming the target command is wrong. Trimmed 2026-12-08 (user: fewer niri shortcuts): no H/J/K/L or U/I copies of the arrow/Page keys, no
monitor binds (one monitor per machine), no XF86Launch1 screenshot copies, height presets, Home/End column jumps,
Ctrl/Shift wheel variants, Alt+grave or Mod+Shift+V. Check `shortcuts KEY` before adding a bind.
