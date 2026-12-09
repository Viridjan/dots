# dots

GNU Stow dotfiles for CachyOS + niri, managed by one script, `sysup`.
Profiles: **vj_desktop** (tower, RX 6700 XT; hostname vj-desktop), **surface** (Surface Pro 9), **plancia** (7900X + RTX 4070 SUPER).

## Install

### Before you start

- CachyOS installed with the **niri** desktop picked in the installer (niri itself is not in the
  package lists).
- Logged in as your user (not root), in a terminal, with sudo and an internet connection.

### One command (any shell: fish, zsh, bash)

```bash
curl -fsSL https://raw.githubusercontent.com/Viridjan/dots/main/install.sh | bash
```

[`install.sh`](install.sh) clones this repo over HTTPS to `~/Projects/dots` (or pulls it) and
runs the first run: `sysup` asks which machine this is (numbered list of `profiles/`; Enter takes
the one matching the hostname) and whether to add KDE Plasma, then does sources, install (orphans
removed and the system upgraded before anything new is installed — every `sysup` upgrade does
this), links, DMS, services, and pending one-time actions. It attempts selected repository
clones after SSH setup. On a new machine, plain `sysup` starts setup. If setup is interrupted
or records a failure, choose **First run or resume setup** from the menu. The installer installs git/python itself
only if missing (with a full upgrade, never a partial one). Safe to re-run.

### When it's done

- Reboot, then log in to the niri session at the greeter.
- `sysup --status` lists the one-time actions still open (SSH key, fingerprint, Bitwarden…).
- If GitHub access needs manual setup, finish that step and resume setup or select **Repositories to clone on this PC**.
- To push this repo, switch it to SSH:
  `git -C ~/Projects/dots remote set-url origin git@github.com:Viridjan/dots.git`.
- First-run details, personal steps, optional extras: [docs/setup.md](docs/setup.md).

### By hand (same result)

```bash
git clone https://github.com/Viridjan/dots.git ~/Projects/dots
bash ~/Projects/dots/scripts/.local/bin/sysup --first-run   # asks the profile, then sets up
```

KDE Plasma can be added next to niri (`sysup --feature kde on`, experimental): see
[docs/setup.md](docs/setup.md#kde-plasma-experimental); problems →
[open an issue](https://github.com/Viridjan/dots/issues/new). A failed run sends a masked
report online (no account; [details](docs/setup.md#failure-reports)).

## Daily use

```bash
sysup              # menu (in a terminal)
sysup --update     # upgrade + install everything listed, clean caches
sysup --check      # audit: orphans, rebuilds, pacnew, security
sysup --status     # profile, features, one-time actions, last check
sysup --help       # every option; sysup -ha lists the action IDs
```

## More

| Doc | Covers |
|---|---|
| [docs/setup.md](docs/setup.md) | first run, personal setup, wifi, calendar, Windows VM, Surface, KDE, failure reports |
| [docs/sysup.md](docs/sysup.md) | sysup command line, re-applying dotfiles, stow, package lists, contributing |
| [docs/desktop.md](docs/desktop.md) | niri workspaces, helpers, gaming |
| [docs/system.md](docs/system.md) | local AI (ollama), Btrfs snapshots, CachyOS optimisations |
| [docs/claude-code.md](docs/claude-code.md) | Claude Code setup |
| [docs/rag-tools.md](docs/rag-tools.md) | Milvus, LightRAG, Claude Context |
| [docs/app-shortcuts.md](docs/app-shortcuts.md) | built-in keyboard shortcuts of the apps in use |
