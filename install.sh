#!/usr/bin/env bash
# One-shot install on a fresh CachyOS/Arch machine, from any shell (fish, zsh, bash):
#   curl -fsSL https://raw.githubusercontent.com/Viridjan/dots/main/install.sh | bash
# Clones the repo (HTTPS) to ~/Projects/dots or updates it, then runs `sysup --first-run`
# (asks the profile and KDE, removes orphans and upgrades before it installs anything). Run it as your user (sysup calls sudo itself). Safe to re-run.
set -euo pipefail

say() { printf '\033[1;34m==>\033[0m %s\n' "$*"; }
die() { printf '\033[1;31merror:\033[0m %s\n' "$*" >&2; exit 1; }

main() {
    local repo=${DOTS_REPO:-https://github.com/Viridjan/dots.git}
    local dir=${DOTS_DIR:-$HOME/Projects/dots}
    (( EUID != 0 )) || die "run as your user, not root"
    command -v pacman >/dev/null || die "pacman not found: this installs on CachyOS/Arch only"
    { : </dev/tty; } 2>/dev/null || die "needs a terminal (it asks questions)"

    # Only what fetching the repo needs. Never a partial `pacman -S` on a stale
    # database: if anything is missing, sync and upgrade everything with it.
    if ! command -v git >/dev/null || ! command -v python3 >/dev/null; then
        say "Installing git and python (with a full system upgrade)"
        sudo pacman -Syu --needed --noconfirm git python </dev/tty
    fi

    if [[ -d "$dir/.git" ]]; then
        say "Updating $dir"
        git -C "$dir" pull --ff-only
    else
        say "Cloning $repo into $dir"
        mkdir -p "${dir%/*}"
        git clone "$repo" "$dir"
    fi

    local sysup="$dir/scripts/.local/bin/sysup"
    # sysup --first-run asks which machine this is (and about KDE), then sets it up.
    say "Running sysup --first-run"
    exec bash "$sysup" --first-run </dev/tty
}

# Called on the last line, so a download cut short by curl runs nothing.
main "$@"
