# dots

GNU Stow dotfiles for CachyOS + niri.
Profiles: **desktop** (tower, RX 6700 XT), **surface** (Surface Pro 9), **plancia** (7900X + RTX 4070 SUPER).

---

## Fresh install

### 1. Before you start

- CachyOS installed with the **niri** desktop picked in the installer (niri itself is not in the
  package lists).
- Logged in as your user (not root), in a terminal, with sudo and an internet connection.

### 2. One command (any shell: fish, zsh, bash)

```bash
curl -fsSL https://raw.githubusercontent.com/Viridjan/dots/main/install.sh | bash
```

[`install.sh`](install.sh) clones this repo over HTTPS to `~/Projects/dots` (or pulls it), asks
which machine this is (numbered list of `profiles/`; Enter takes the one matching the hostname),
then runs `sysup --first-run`: sources, then install (orphans removed and the system upgraded
before anything new is installed — every `sysup` upgrade does this), links, DMS, services, and
every one-time action not done yet. It installs git/python itself only if missing (with a full
upgrade, never a partial one). It also asks once whether to add KDE Plasma (below). Safe to re-run.

### 3. When it's done

- Reboot, then log in to the niri session at the greeter.
- `sysup --status` lists the one-time actions still open (SSH key, fingerprint, Bitwarden…).
- Your other repos (`projects.toml`) clone over SSH: after the SSH key action, run
  `sysup --actions repos`.
- To push this repo, switch it to SSH:
  `git -C ~/Projects/dots remote set-url origin git@github.com:Viridjan/dots.git`.

### KDE Plasma (experimental)

Plasma can be installed **next to** niri: both sessions show at the login screen, and niri/DMS
stay set up as before. Turn it on per machine (install.sh asks once):

```bash
sysup --feature kde on && sysup --update     # off: sysup --feature kde off
```

It installs the `[feature.kde]` set from `packages.toml` (`plasma-meta`). Not tested on a real
machine yet: if something breaks, please [open an issue](https://github.com/Viridjan/dots/issues/new)
with the failing step (the failure report below has it).

### Failure reports

When a `sysup` run fails, it sends a short report (failed steps, warnings, last 200 log lines)
to the ntfy.sh topic in `packages.toml` `[report]`, with no account. Home path, user name and
secret-looking strings are masked first, but the topic is public: anyone who reads this repo can
read the reports. Receive them on the desktop (`sysup-reports` user service: saves to
`~/.local/state/dots/reports/` and shows a notification), in the ntfy phone app, or at
https://ntfy.sh/app (subscribe to the topic). Turn it off on one machine with
`[report]` `url = ""` in `~/.config/sysup/config.toml`.

### By hand (same result)

```bash
git clone https://github.com/Viridjan/dots.git ~/Projects/dots
bash ~/Projects/dots/scripts/.local/bin/sysup --profile desktop   # or plancia, surface
bash ~/Projects/dots/scripts/.local/bin/sysup --first-run
```

`sysup` does everything:
- installs the package lists for the machine's profile via paru / flatpak
- installs missing npm or Flatpak prerequisites when their tools/apps are selected,
  and configures Flathub before installing Flatpak apps
- deploys the chosen dotfile set via stow (profile auto-detected from hostname
  until you pick one with `sysup --profile`)
- installs Codex CLI with the official standalone installer (then run `codex login`)
- enables systemd services
- sets up Claude Code plugins

Afterwards, use `sysup` (see below) for day-to-day maintenance.

LibreOffice is excluded from installation. Both `libreoffice-fresh` and
`libreoffice-still` are in `packages.toml`'s removal list, so the install and
update actions remove either edition when installed. The LibreOffice niri
window rule has also been removed.

### 4. Personal setup (after the script)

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
# SuiteCRM — local CRM (http://localhost:8088)
cd ~/Projects/dots && docker compose -f suitecrm/compose.yaml up -d
# Windows VM — desktop only (web UI: http://localhost:8006, RDP: localhost:3389)
cd ~/Projects/dots/windows && docker compose up -d
# Shared folder: ~/Shared on host → \\host.lan\Data inside Windows (map as network drive)
```

**Calendar: Dux Calendar, not Thunderbird.** Dux Files is the file manager and Dux
Calendar the calendar (both set as defaults in `mimeapps`; `dsearch` and `dcal`
user services are enabled by sysup). Per machine, by hand: sign in with
`dcal account add google`, check `dcal account list`, then stop Thunderbird's
duplicate reminders with a `user.js` in its profile that sets
`calendar.alarms.show`/`playsound`/`showmissed` to `false` and every
`calendar.registry.<id>.disabled` to `true` (applies at Thunderbird's next start).

**SuiteCRM.** The local installation runs SuiteCRM 8.10.2 with PHP/Apache,
MariaDB, a scheduler and a background worker in Docker. Open
http://localhost:8088 and log in as `admin`; the generated password is
`ADMIN_PASSWORD` in `suitecrm/.env` (excluded from Git). Application and database
data persist in Docker volumes. See [SuiteCRM setup and commands](suitecrm/README.md)
for stopping, logs, backups and rebuild details. This setup is managed separately
from `sysup`.

**Surface only — `vjsurface`.** Run it before or after `sysup`, as often as
you like. It restores `pacman.conf`/mirrorlists that lost repos to a pacnew
overwrite, installs `linux-surface` + headers + `iptsd`, makes GRUB boot
linux-surface (CachyOS pins `GRUB_TOP_LEVEL` to linux-cachyos), checks the
touchscreen daemon and relinks dotfile folders that stow split. Every step is
a no-op when done, a failure never stops the others, and it always ends with a
summary (log: `~/.local/state/dots/vjsurface.log`).

---

## sysup — command line

```bash
sysup --update                  # upgrade + install every missing listed package (= --actions install), clean caches (the common one)
sysup --check                   # audit only, report
sysup --actions install,audit   # run exactly these action IDs
sysup --status                  # profile, features, one-time actions + dates, backups
sysup --help                    # everything else
```

Bare `sysup` in a terminal opens a menu (needs `fzf`): update, check, actions
(grouped, Enter marks, Ctrl-R or the top Run row runs them), repos, options
(`--adopt`, `--clean`), profile. **Repos to clone on this PC** lists
`projects.toml` plus your GitHub account's non-archived repos; your last choice is
pre-marked and repos added since then start marked. Save stores the marks for this
machine and clones the missing ones (`sysup --actions repos`); unmarking never deletes
a clone. **Profile** shows the status and changes the GitHub account (default: the
`gh` login). Esc goes back; a run
ends sysup with that run's exit status. Outside a terminal it prints the help.

- **Profiles** (`profiles/<name>.toml`): hardware + package lists + feature
  switches. `desktop`, `surface` and `plancia` (Ryzen 9 7900X + RTX 4070 SUPER
  tower; NVIDIA userspace only, the driver comes from CachyOS chwd) ship; add a
  file for another machine. On `plancia` the one-time action `nvidia-niri`
  applies the niri wiki's driver profile that keeps niri at ~100 MiB of VRAM
  instead of ~1 GiB; log out and back in after.
- **Choose this machine's profile:** `sysup --profile NAME [--dotset SET]`.
  Without it, the profile whose `hostname` is part of the host name is used.
- **Dotfile sets** (`dotsets/<name>/`): stow packages. `viridjan` is mine; a
  friend adds `dotsets/<their-name>/` with the same shape and picks it with
  `--dotset`. `none` = don't touch dotfiles.
- **Local config** `~/.config/sysup/config.toml` (not in git; moved there from
  `~/.config/sysup/` on the first run): profile/set, `[paru]`/`[flatpak]`
  `add` (this machine only) and `remove` (demoted to a dependency, removed only
  if nothing needs it), `[declined]` (never install), `[ignored]` (unlisted
  installs not to report), `[once]` (one-time action dates), `[select]`
  `dotfiles`/`repos` (subsets; missing = all; `repos` + `repos_seen` are written by the
  repo menu), `github` (repo-menu account), `[display]` `text_scale`
  (e.g. `1.3`, applied by the dotfiles deploy). `[declined]`, `[select] dotfiles` and
  `[display]` are edited by hand.
- **Sorting packages:** `sysup --pkg WHERE NAME...` with WHERE `shared`
  (`packages.toml`), `profile` (this machine's profile file), `local`, `remove`
  or `ignore`. App IDs with two dots (`com.x.Y`) or installed flatpaks go to the
  flatpak lists. `shared`/`profile` edit tracked files: commit afterwards.
- **One-time setup:** `sysup --status` lists the one-time actions with the date
  each last ran ok; run one with `sysup --actions ID`, hide one with
  `sysup --skip-once ID`. "never run" means no successful run was recorded; the
  feature may already be configured.
- **Fixes after a run:** problems with a known fix (stow conflicts, unlisted
  packages, install conflicts, failed AUR builds, pacnew files, orphans) are
  offered one by one after the recap, in a terminal only. Enter skips.
- **Update check:** as soon as sysup starts (before the menu, in a terminal), it fetches
  the dots repo and, when behind, pulls and relaunches without asking.
- **Dotset backups:** two local git tags per set, `backup/<set>/1` (newest) and
  `/2`, taken before deploy, dms-import and git export; the oldest is dropped.
  Only when the set changed. Never pushed. `sysup --restore 1|2` puts one back
  (working tree only; the replaced state becomes backup 1, so it can be undone).
- **Flatpak apps**: an app replaced for good goes in `packages.toml`
  `[flatpak].remove` (uninstalled after the installs).
- **Conflicting packages**: a listed package that conflicts with an installed
  one replaces it in the same pacman transaction, so a failed build removes
  nothing. Protected packages (kernels, glibc, pacman…) are never swapped.

---

## Claude Code

The Claude setup action checks user-scope plugins before installing them.
Graphify is managed as a Claude skill: the `graphifyy` CLI comes from the uv
package list, and setup runs `graphify install --platform claude` only when
the Graphify skill is missing. Installation failures retain their error output.

**RAG tools** (desktop, `rag-stack` feature; details in `docs/rag-tools.md`):
the same action starts Milvus (`rag/docker-compose.yml`, 127.0.0.1:19530, data in
`/mnt/data/milvus`) and registers the `claude-context` and `godot` MCP servers for
Claude Code and Codex. The ollama action pulls `nomic-embed-text`; LightRAG runs one
server per document set from the template `lightrag@.service`: `lightrag@summit`
(127.0.0.1:9621) and `lightrag@dots` (127.0.0.1:9622), settings in
`~/.local/share/lightrag/<set>/.env`. It uses the capped `qwen3.5`, so set
`EMBEDDING_TIMEOUT=600`. Index a project's docs with `lightrag-index <project-dir>` (starts the set's server, syncs, waits, stops; `--dry-run`, `--keep-running`). The dots docs re-index daily by themselves (`lightrag-index@dots.timer`; log: `journalctl --user -u lightrag-index@dots`).
First index per repo, by hand: ask the agent to `index_codebase` the repo (Claude
Context); for LightRAG upload docs at http://127.0.0.1:9621 or drop them in
`~/.local/share/lightrag/summit/inputs/` and scan.

Always open Claude Code from `~/Projects`, not from `~/Projects/dots`:

```bash
cd ~/Projects && claude
```

Memory and project context are scoped to the working directory at launch.
Opening from `~/Projects/dots` creates a separate scope — prior conversation context
and memory won't load.

When working on dots inside a Claude session, just `cd ~/Projects/dots` from within it.

### Launching Claude

The fish `claude` function launches the Claude Code binary directly and passes
all arguments through. The former `claude-auto-retry` wrapper built a POSIX shell
command for tmux that fish rejected (`rc=$?`), causing an immediate `[exited]`.
Existing fish sessions can reload the fix with:

```fish
source ~/Projects/dots/dotsets/viridjan/fish/.config/fish/functions/claude.fish
```

For a one-off direct launch, use `command claude` in fish.

### Statusline

The statusline is assembled by `~/.claude/statusline.sh`, which runs each segment
script (caveman, ponytail, model, topic + directory) and glues the output together.
`[TOPIC: …]` uses the latest nonempty manual `/rename` title, falling back to
an automatic title only when no manual title exists. Transcript JSON spacing
is irrelevant; incomplete or malformed lines are skipped.
`[DIR: …]` abbreviates the home directory and its descendants with `~`, while
similarly named sibling directories retain their full paths. Both tags need `jq`. Plugin paths are
resolved at runtime, so a plugin update never requires touching `settings.json`.

To add a segment, add one line to `statusline.sh` — nothing else needs changing.

---

## Contributing to this repo

A `pre-commit` hook first blocks staged secrets (token/private-key patterns and
paths like `auth.json`, `.credentials.json`, `id_ed25519`; it prints only a
6-character prefix), then runs `shellcheck` on staged shell scripts and blocks
the commit on errors. It is registered automatically by `sysup` (via
`core.hooksPath`), or by hand:

```bash
git -C ~/Projects/dots config core.hooksPath .githooks
```

ShellCheck warnings are advisory; only errors block. If `shellcheck` isn't
installed that step does nothing, so commits still work on a fresh clone.

GitHub Actions (`.github/workflows/test.yml`) runs the unittest suite and
ShellCheck on every push. The CI runner has Stow 2.3, whose conflict messages
are worded differently from Stow 2.4; `sysup` parses both.

Fish completions for `sysup` (flags, and `--actions` IDs read live from the
script) ship in the `fish` package.

---

## Re-applying dotfiles (existing machine)

After pulling new changes from this repo:

```bash
sysup --actions stow-symlinks
```

By hand (packages live in the dotfile set, `scripts` at the repo root):

```bash
cd ~/Projects/dots && stow --no-folding --restow -t ~ scripts   # keeps ~/.local/bin a real dir
cd ~/Projects/dots/dotsets/viridjan
stow --restow -t ~ alacritty DankMaterialShell fish fonts gtk-3.0 gtk-4.0 \
     micro mimeapps mpd paru qt5ct qt6ct spotify-player vesktop VSCodium claude \
     cave caveman
# niri is NOT stowed — it uses file-level symlinks (DMS owns ~/.config/niri/),
# including the machine files from dotsets/viridjan/<profile>/. Re-run sysup.
```

`-t ~` is required: the repo lives at `~/Projects/dots`, so stow's default target
(the parent dir) would be `~/Projects`, not `~`. Always pass `-t ~`.

Or just re-run `bash scripts/.local/bin/sysup` — it's idempotent.

### Stow conflicts are no longer adopted automatically

**Behaviour change.** `sysup` used to deploy every package with
`stow --adopt`. When a real file already sat at a target path, `--adopt` moved
that file *into the repo* — overwriting the tracked copy with whatever was live
— and then symlinked to it. On a machine whose config had drifted this silently
replaced repo content, and the only evidence was an unexplained `git diff`.

Now a conflict is reported and left alone. Nothing is overwritten and no user
file is deleted. To take the live files over deliberately:

```bash
sysup --adopt      # backs up every conflicting file first
```

Backups go to unique `~/.local/state/dots/adopt-backup-<timestamp>-<suffix>/`
directories, outside the tracked tree. `live/` and `repo/` preserve both versions
before anything is moved. A failed backup, missing source or unrecognised Stow
conflict cancels adoption for that package.

Common packages are restowed in one operation each. Stow checks for conflicts
before changing links, so a conflicting file does not remove that package's
already-working symlinks.

### Review and upload changes

Run actions by ID, e.g. `sysup --actions export,dotfiles-export`, or mark them in the bare `sysup` menu.

**Refresh configuration links** starts checked so new tracked settings get linked.
It does not copy DMS overrides; conflicts remain untouched unless `--adopt` was
explicitly passed. Optional **DMS settings & Git** actions are:

- **Save live DMS settings to repository** — copy overrides except curated colors.
- **Apply repository DMS settings** — overwrite all seven live overrides, including colors.
- **Review and upload Git changes** — review changes, commit and push with confirmations.
- **Install DMS plugins** — install configured plugins.

There is one DMS import entry. Save/export runs before Git upload, followed by
configuration links and DMS import. DMS import neither pulls Git nor deploys links.
Noninteractive `--yes` retains its existing dotfiles phase (links plus DMS import).

Upload first asks whether to stage **all non-ignored repository changes**, then
shows the staged diff, asks for a commit message, and confirms commit/push to
the branch's configured upstream. Existing local commits are pushed too.
Cancelling after staging leaves changes staged. Commit failures prevent pushing;
push failures preserve local commits, and rerunning upload can retry a clean
working tree. It never force-pushes and does not run automatically with `--yes`.

### AUR build-time estimate

Bootstrap and `--update` print it right before upgrading. It shows how long pending AUR builds should take, e.g. `12 AUR builds pending — est. ~75 min (…); no history: newpkg`.
The figure is each package's last build time, recorded automatically in
the repo's `build-times.tsv` (commit it to share history between machines). Nothing shows when no unheld AUR updates are pending. Held packages are excluded; packages
never built under this feature show as "no history" until their first upgrade.

### Only one run at a time

`sysup` takes an flock on `~/.local/state/dots/sysup.lock` before it
rotates the log or touches anything. A second invocation exits immediately with
a clear message. The lock is held on an open file descriptor, so the kernel
releases it however the process ends. `--help` never takes it.

Exit status is nonzero if any requested action failed; the end-of-run summary
lists each action as succeeded, failed, or skipped (with the reason, so an
intentional skip is distinguishable from one caused by an earlier failure).
Unexpected command failures stop the run and print the failure recap. They do
not continue into dependent operations; explicitly handled recoverable failures
can still permit independent cleanup.

Installer pipelines report download failures even when the receiving shell
exits successfully. Failed cache cleanup is recorded in the recap and does not
print “caches cleaned”; independent work can continue, with a nonzero final
status. AUR sources of installed packages are kept; clones of uninstalled ones
are deleted on every cleanup, as is Claude Code's removed-skills folder
(`~/.claude/skills/.trash`). `--clean` wipes the whole paru/yay cache.

Kernel removal checks which package owns the running kernel image. It refuses
to remove that package, or to proceed when ownership cannot be determined.
After a kernel upgrade, reboot before trying again if the old image is gone.

Run isolated regression and preservation checks with:

```bash
python3 -B -m unittest discover -s tests -v
```

Set `VJUPDATE_SCRIPT=/path/to/snapshot` to run the same tests against an older
script. Tests use a temporary home and restricted PATH with mocked system tools.

### Safety checks

Borrowed from aconfmgr, decman, metapac, dotbot and other dotfile repos (2026-10-27):

- **Preflight:** refuses to run as root, warns under 5 GiB free on `/`
  (`SYSUP_MIN_FREE_GB`), keeps an existing sudo ticket alive during long runs.
- **One password per run:** `--update`/`--yes` ask once. Builds run in their own terminal,
  so for the run sysup adds `/etc/sudoers.d/zz-sysup-run` (sudo without a
  password) and removes it on exit, or after 6 h if sysup was killed.
- **Offline:** without DNS sysup waits up to 50 s, then skips every network
  step (sources, upgrade, installs, flatpak, project pulls, tool updates) with one
  `offline (DNS)` warning; only cache cleanup runs. Rerun when online.
- **No removal before download:** `[paru].remove` packages are force-removed only
  after their replacements downloaded; a failed download keeps them.
- **Protected packages:** kernels, firmware, microcode, limine, base, glibc,
  pacman and keyrings are never removed by any path.
- **AUR update review:** before each upgrade, every pending AUR update's
  PKGBUILD diff is saved to `~/.local/state/dots/aur-review/<pkg>.diff`.
  Diffs that add suspicious lines (curl, wget, base64, eval, `| sh`…) hold the
  package back unless an interactive run confirms it.
- **AUR source keys:** `validpgpkeys` from updated packages are imported into
  your user keyring, which is what makepkg checks.
- **niri validation:** new niri links are tested with `niri validate` in a
  temporary copy first; an invalid config leaves the live links unchanged.
- **Link cleanup:** packages left out of `[select] dotfiles` are unstowed, and broken
  links into the repo are removed from `~/.config`, `~/.local/bin` and
  `~/.local/share/applications`.
- **Pinned installers:** `@sh <url>` lines in `.install-scripts.list` run only
  if the script is unchanged since its last run. A change shows a diff and asks;
  `--yes` skips it.

---

## Stow operations

### Add a new config package (app not yet tracked)

```bash
# 1. Create the package structure
mkdir -p ~/Projects/dots/dotsets/viridjan/<pkg>/.config/<pkg>

# 2. Copy the live config into the package
cp -r ~/.config/<pkg>/. ~/Projects/dots/dotsets/viridjan/<pkg>/.config/<pkg>/

# 3. Remove the real directory so stow can create a clean symlink
rm -rf ~/.config/<pkg>

# 4. Stow it
cd ~/Projects/dots/dotsets/viridjan && stow -t ~ <pkg>
```

Result: `~/.config/<pkg>` becomes a directory-level symlink to `~/Projects/dots/dotsets/viridjan/<pkg>/.config/<pkg>`.
sysup picks up every folder in the set automatically (leave it out of `[select] dotfiles` to skip).
Any file the app writes inside it will land directly in the repo.

### Add files to an existing package (e.g. a new subdir)

```bash
# 1. Copy the new files/dir into the existing package
cp -r ~/.config/<pkg>/<subdir> ~/Projects/dots/dotsets/viridjan/<pkg>/.config/<pkg>/<subdir>

# 2. Remove the real copy
rm -rf ~/.config/<pkg>/<subdir>

# 3. Restow the package to pick up the new entries
cd ~/Projects/dots/dotsets/viridjan && stow --restow -t ~ <pkg>
```

(`niri` is the exception — its `dms/` dir is owned by DMS and is not stowed.)

### Sync changes back to the repo (after an app auto-updates its config)

Nothing to do — because the configs are symlinks into `~/Projects/dots`, any write
by an app goes directly into the repo. Just `git add` and commit.

### Remove a package from stow (stop tracking it)

```bash
cd ~/Projects/dots/dotsets/viridjan && stow -D -t ~ <pkg>   # removes symlinks, leaves real files in ~/Projects/dots
rm -rf ~/Projects/dots/dotsets/viridjan/<pkg>          # optionally delete from repo too
```

### Verify symlinks are healthy

```bash
# Check that all managed dirs are symlinks, not real directories
ls -la ~/.config/ | grep '^l'

# Re-apply all packages (safe to run repeatedly; won't overwrite existing symlinks).
# Use sysup, not `stow */` — the latter would fold ~/.config/niri into a
# symlink and break DMS, and would target ~/Projects instead of ~.
bash scripts/.local/bin/sysup
```

---

## Packages

Stow packages of the `viridjan` dotfile set (`dotsets/viridjan/<pkg>/`); `scripts` lives at the repo root.
Package *lists* (what gets installed) are in `packages.toml` and `profiles/<name>.toml`:
`[paru]` / `[flatpak]` packages, `[systemd]` units to enable (dropping one
disables it on the next run), `[npm]` / `[uv]` global tools, and `[ufw] allow`
firewall rules (one `ufw allow <rule>` each, applied with the services; add-only).
`[paru].pin` takes `repo/name` entries (e.g. `extra/go`): that package is always
installed and upgraded from that repo, even when another repo has a newer build.

Software built from a git repo: give its `projects.toml` entry a `build` command. Install and
`sysup --update` pull it (fast-forward only) and rerun the build when the
commit changed; a repo with uncommitted changes is skipped. Example (dux-player):

```toml
[[repo]]
name = "dux-player"
url = "https://github.com/Conava/dux-player.git"
build = "git submodule update --init --recursive && make build && make install PREFIX=\"$HOME/.local\""
```

| Package | What it stows |
|---|---|
| `niri` | `~/.config/niri/` — common kdl files (cfg/ minus display+input) |
| `desktop` | `~/.config/niri/cfg/display.kdl` + `input.kdl` + `surface-layout.kdl` (empty) for the tower |
| `surface` | `~/.config/niri/cfg/display.kdl` + `input.kdl` + `surface-layout.kdl` (50% default window width) for Surface Pro 9 |
| `fish` | `~/.config/fish/` |
| `alacritty` | `~/.config/alacritty/` |
| `micro` | `~/.config/micro/` |
| `VSCodium` | `~/.config/VSCodium/` |
| `DankMaterialShell` | `~/.config/DankMaterialShell/` |
| `gtk-3.0` | `~/.config/gtk-3.0/` |
| `gtk-4.0` | `~/.config/gtk-4.0/` |
| `qt5ct` | `~/.config/qt5ct/` |
| `qt6ct` | `~/.config/qt6ct/` |
| `vesktop` | `~/.config/vesktop/` — settings.json + settings/ (Vencord config + quickCss) |
| `mimeapps` | `~/.config/mimeapps.list` — VLC opens every video type it declares (sysup adds new ones on deploy) |
| `paru` | `~/.config/paru/paru.conf` |
| `claude` | `~/.claude/settings.json` + `statusline.sh` + skills (incl. `pixel-art-studio`) |
| `caveman` | `~/.config/caveman/config.json` — caveman plugin `defaultMode: ultra` |
| `cave` | `~/.cave/` — Cave AI agent config + ollama extension |
| `brave` | `/etc/brave/policies/managed/` — Brave managed policy (stowed to `/` with sudo): Discord loopback, spell check, Cast off, 1clickVPN extension blocked |
| `ollama` | `/etc/systemd/system/ollama.service.d/` — ROCm + 40% resource-limit drop-ins (stowed to `/` with sudo) |
| `fonts` | `~/.local/share/fonts/` — user fonts (Luminari) |
| `mpd` | `~/.config/mpd/mpd.conf` |
| `spotify-player` | `~/.config/spotify-player/keymap.toml` |
| `scripts` | `~/.local/bin/{sysup,vjsurface,start-windows,start-battlenet,gamescope-media,launcher-ws,…}` + `.desktop` launchers — stowed `--no-folding`, so installers own the rest of `~/.local/bin` |

**Per-device app config:** copy a package to `<pkg>@<profile>` (e.g.
`cp -r dotsets/viridjan/alacritty dotsets/viridjan/alacritty@surface`), edit the copy, then
`sysup --actions stow-symlinks` on that machine. That profile uses the copy; every other
profile keeps `<pkg>`. Changes made on one side don't reach the other.

**niri note:** `cfg/display.kdl`, `cfg/input.kdl`, and `cfg/surface-layout.kdl` are NOT in the `niri` package —
they come from `dotsets/viridjan/desktop/`, `…/surface/` or `…/plancia/`, matching the profile name.
The `dms/` directory is auto-generated by `dms setup` and not tracked.

---

## niri workspaces and helpers

| # | Workspace | Gets |
|---|---|---|
| 1 | social | MailCraft, WhatSie, Telegram, Vesktop |
| 2 | media | dgop (launched by hand), Spotify, game launchers (Steam, Bottles, Battle.net) |
| 3 | main | Brave at login (last session's tabs); games open here without taking focus |
| 4 | extra | everything else |

Names and order are shared by every machine (`workspace` lines in `config.kdl`; their order is the
order on the monitor). `niri-ws-order` (run at login) moves them back into that order — run it by hand
after a config reload shuffled them. Which apps open at login is per machine: `[autostart] apps` in
`packages.toml` (all), `profiles/<name>.toml`, and local `~/.config/sysup/config.toml` `[autostart]`
`add`/`remove`; sysup writes them to `~/.config/niri/cfg/autostart.kdl` (`sysup --actions stow-symlinks`).

New windows never take focus (a global `open-focused false` rule; click or
use a keybind to focus them), except Alacritty and Brave opened from ⌘Space, ⌘⏎ or ⌘⌥B, and password prompts (polkit, gcr, pinentry).
Telegram's media viewer opens floating, never fullscreen. Windows never stack vertically on their own: there are no consume/expel binds
except `Mod+.` (expel, to undo a drag-and-drop stack). Helpers from
[awesome-niri](https://github.com/niri-wm/awesome-niri), installed via
`packages.toml` and started in `config.kdl`:

- **nirius** — `Mod+Alt+B/S/D/W/T/M` focus Brave/Spotify/Vesktop/WhatSie/Telegram/MailCraft, launching it if not open.
- **nirinit** — saves the window layout every 5 min and restores it at login; apps the autostart already opens are in `dotsets/viridjan/nirinit/` skip list.
- **iio-niri** (Surface) — rotates the screen with the accelerometer.

Where new apps open (`launcher-ws`, started in `config.kdl`):

- **⌘Space launcher, ⌘⏎, ⌘⌥B** — the app opens on the workspace where you pressed ⌘Space, even if you
  switched away while it loaded. Apps with their own workspace (above) still go there.
  A terminal or browser opened this way also takes focus; opened by scripts, it doesn't.
  So does a new Brave/terminal window you open from inside the app (Ctrl+N, Ctrl+Shift+N);
  Picture-in-Picture and dialogs stay unfocused.
- **Started by Claude Code or Codex** — the app opens unfocused on the workspace of the agent's
  terminal, rules included. An app that is already running opens its new window where you are.

## Gaming

### Steam game launchers

Games stay out of the app launcher: this removes every Steam game `.desktop`
entry in `~/.local/share/applications/` (sysup's old `steam_app_*` ones, the ones
Steam creates on install, Discord's). Tracked launchers such as Battle.net stay.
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

The audit also reports package config files you changed in `/etc` (only ones
new since the last audit), DMS started twice (service plus niri spawn), and
missing logins for installed tools (gh, SSH key, Claude, Codex,
spotify_player, Vesktop). `sysup --actions lostfiles` lists files no package owns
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
- CPU vulnerabilities the kernel reports as unmitigated.

Usage comes from DankMaterialShell (launcher history + per-window focus time in
`~/.local/state/DankMaterialShell/`). Focus tracking began 2026-10-24, so the
unused check prints its start date until 60 days of history exist. Terminal apps
are never flagged. Standalone: `python3 scripts/.local/lib/sysup/sysup.py unused PLANDIR [DAYS]`.

### EmuDeck

Installed as `emudeck-bin` (AUR). After the first install, open **EmuDeck** from
the app menu and run its wizard: it downloads the emulators and creates the ROM
folders. The app itself updates through paru; emulators update via
`flatpak update` and EmuDeck's "Update emulators".

### Keyboard shortcut pass-through

`Mod+Escape` toggles keyboard shortcut inhibition — when active, all keys pass through to the focused app (useful in games where niri intercepts shortcuts like `Mod+F`). Press `Mod+Escape` again to restore normal keybinds.

### Battle.net

Installed in the Wine prefix `~/Games/battlenet` (originally by Lutris, which
is no longer used). Launch it from the app menu (**Battle.net**) or with
`start-battlenet`: it runs `umu-run` with the newest Steam GE-Proton, falling
back to `proton-cachyos`. The launcher window goes to `media`, games to `games`.
If it won't start, a stale session may hold the prefix:
`env WINEPREFIX=$HOME/Games/battlenet ~/.local/share/Steam/compatibilitytools.d/GE-Proton*/files/bin/wineserver -k`.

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

---

## Local AI (ollama)

Desktop only (`ollama-model` feature). sysup enables `ollama.service`,
pulls `qwen3.5` (6.6 GB), then rebuilds each
`scripts/.local/share/ollama/<name>.Modelfile` as model `<name>`; install and
`--update` runs do both, so revised tags arrive automatically. Add a model to
`models=` in `setup_ollama`.

```bash
ollama run qwen3.5                         # chat; /bye quits
ollama run qwen3.5 "question"              # one answer
cat file | ollama run qwen3.5 "summarize"  # file contents go into the prompt
ollama ps                                  # loaded models, GPU vs CPU share
ollama stop qwen3.5                        # free VRAM now (idle unload is 1 min)
```

`ollama.service.d/limits.conf` caps it at about 40% of the machine:

| Resource | Limit | How |
|---|---|---|
| CPU | 40% of 16 threads | `CPUQuota=640%` |
| RAM | 40%, soft | `MemoryHigh=40%`: throttles and swaps above it, never kills |
| VRAM | qwen3.5: 26 of 33 layers on GPU | `num_gpu 26` in `scripts/.local/share/ollama/qwen3.5.Modelfile`; the rest runs on CPU (≈19 tokens/s against 53 uncapped). ollama 0.40 ignores `OLLAMA_GPU_OVERHEAD`/`OLLAMA_MAX_LOADED_MODELS` |
| Idle models | unloaded after 1 min | `OLLAMA_KEEP_ALIVE=1m`, so two models rarely share VRAM |
| GPU compute | none | Linux has no GPU share control; it is only busy while answering |

The drop-in directory is a link into the repo, so an edit lands immediately but
applies only after `sudo systemctl daemon-reload && sudo systemctl restart ollama`.
sysup's dotfiles step does that when systemd reports the unit changed.

---

## Btrfs snapshots

Handled automatically by `sysup`:

| Component | Role |
|---|---|
| `snapper` | Core snapshot tool — creates/manages/prunes btrfs snapshots |
| `snap-pac` | Pacman hooks — auto-snapshots root before/after every package operation |
| `btrfs-assistant` | GUI for browsing and restoring snapshots |
| `snapper-timeline.timer` | Systemd timer — takes periodic timeline snapshots |
| `snapper-cleanup.timer` | Systemd timer — prunes old snapshots per retention config |

`sysup` creates the snapper root config (`snapper -c root create-config /`) on first run and enables both timers.

To browse and restore snapshots:

```bash
btrfs-assistant         # GUI
snapper -c root list    # CLI list
snapper -c root diff <N> <M>   # diff between snapshots N and M
```

To restore a file from a snapshot:

```bash
# Snapshots live at /.snapshots/<N>/snapshot/
cp /.snapshots/<N>/snapshot/path/to/file ~/restored-file
```

---

## System optimisations (CachyOS / Arch)

Most of these are automated — run `sysup --actions optimize`. It applies steps 1–5 below idempotently: CPU governor,
disabling NetworkManager-wait-online, masking lvm2-monitor, the rate-mirrors 2h
delay, the AMD GPU performance udev rule, and pacman's `VerbosePkgLists` (install and
upgrade lists as a table, one package per row; paru follows it too). It also comments out CachyOS's `DisableDownloadTimeout`, so a stalled download aborts instead of hanging forever (both also re-checked before every upgrade). Step 7 (EFI cleanup) stays manual
(EFI needs review); step 8 (autologin) is a DMS setting.

**LTS kernel (2026-12-05).** Profiles with feature `lts-kernel` (desktop, plancia) list
`linux-cachyos-lts` and mainline `linux-cachyos` (+ headers); the optimize action moves `*lts`
to the front of `BOOT_ORDER` in `/etc/default/limine` and runs `limine-update`, so LTS boots
by default and mainline stays the next entry (rollback: pick it in the boot menu). On Plancia
the NVIDIA module must exist for both kernels (`sudo chwd -a -f`). The Surface boots GRUB:
`vjsurface` installs and boots `linux-surface-lts` when the linux-surface repo ships it,
otherwise `linux-surface` (generic LTS kernels lack the touch/pen patches). Output mode/VRR is set in `dotsets/viridjan/desktop/.config/niri/cfg/display.kdl`
(`mode "3440x1440@165"`, VRR omitted entirely = off), which is the **only**
`output` block in the config tree — DankMaterialShell's auto-detected
`dms/outputs.kdl` is deliberately **not** included. Include order does not
save you here: for keyed nodes like `output "NAME"`, niri takes the *first*
occurrence, so re-adding that include ahead of this file would silently make
every edit to it inert (this cost days of misdiagnosis in Aug 2026 — see
CLAUDE.md "Merge semantics"). 165Hz is the monitor's real native mode and was
never the problem; VRR itself causes luminosity/brightness flicker on this
panel, even on-demand, so it's disabled outright (2026-08-25) — the
steam_app game window-rule no longer requests VRR either, and
the desktop profile's `[autostart]` re-asserts `vrr off` at session start.
`dms/outputs.kdl` was deleted outright rather than just un-included, so it
can't tempt anyone into re-adding the include and silently reintroducing the
bug. If DMS regenerates it, it stays inert — nothing includes it.

The sections below document what each step does, for manual application or review.

### 1. CPU governor

```bash
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
# Should be 'performance' on a desktop. If 'powersave':
```

Edit `/etc/default/cpupower-service.conf`, uncomment:
```
GOVERNOR='performance'
```
Then:
```bash
sudo systemctl restart cpupower.service
sudo cpupower frequency-set -g performance
powerprofilesctl set performance   # if power-profiles-daemon is running
```

### 2. Disable NetworkManager-wait-online

Delays boot by waiting for full network. Not needed on desktop.

```bash
sudo systemctl disable NetworkManager-wait-online.service
```

### 3. Mask lvm2-monitor if no LVM

```bash
lsblk   # check for any lvm2 volumes
sudo systemctl mask lvm2-monitor.service
```

### 4. cachyos-rate-mirrors — delay post-boot run

The timer fires 10 min after every boot by default. Override to 2h:

```bash
sudo mkdir -p /etc/systemd/system/cachyos-rate-mirrors.timer.d
sudo tee /etc/systemd/system/cachyos-rate-mirrors.timer.d/override.conf << 'EOF'
[Timer]
OnBootSec=2h
EOF
sudo systemctl daemon-reload
```

### 5. AMD GPU performance level

```bash
cat /sys/class/drm/card*/device/power_dpm_force_performance_level
# If 'auto', create a persistent udev rule:
sudo tee /etc/udev/rules.d/99-amdgpu-performance.rules << 'EOF'
ACTION=="add", SUBSYSTEM=="pci", ATTR{vendor}=="0x1002", ATTR{class}=="0x030000", ATTR{power_dpm_force_performance_level}="high"
EOF
sudo udevadm control --reload-rules && sudo udevadm trigger
```

### 6. fstab — add noatime to non-btrfs mounts

btrfs mounts should already have `noatime` from the CachyOS installer.
Check any ext4 or other mounts:

```bash
grep -v noatime /etc/fstab | grep -v '^#' | grep -v tmpfs
# Add noatime to any data drives (e.g. defaults,noatime,nofail)
```

### 7. EFI boot entry cleanup

Duplicate entries from reinstalls slow firmware POST time.

```bash
efibootmgr   # review the list
# Keep: current boot entry, actual bootloader (Limine/systemd-boot), hard drive fallback
# Remove duplicates:
sudo efibootmgr -b <XXXX> -B   # repeat for each duplicate
```

### 8. No autologin

Autologin stays off (`greeterAutoLogin` false in the shared DMS settings.json). The password typed at
the greeter unlocks the login keyring through `pam_gnome_keyring` (`sysup --actions keyring-pam`), so
no keyring prompt follows. With autologin the keyring stays locked and asks at every login; a blank
keyring password stores secrets unencrypted and gnome-keyring 51.1 then corrupts the file on multi-line
secrets (it fails to load at the next start). Toggling autologin in DMS moves a user-owned file over
`/etc/greetd/config.toml`; `sysup --actions optimize` puts it back to root:root 0644.
