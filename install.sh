#!/usr/bin/env bash
# One-shot install on a fresh CachyOS/Arch machine:
#   bash <(curl -fsSL https://raw.githubusercontent.com/Viridjan/dots/main/install.sh)
# Installs git/fzf/python, clones the repo (HTTPS) to ~/Projects/dots or updates it,
# asks for the profile when the hostname matches none, then runs `sysup --first-run`.
# Run it as your user (sysup calls sudo itself). Safe to re-run.
set -euo pipefail
REPO=${DOTS_REPO:-https://github.com/Viridjan/dots.git}
DIR=${DOTS_DIR:-$HOME/Projects/dots}

say() { printf '\033[1;34m==>\033[0m %s\n' "$*"; }
die() { printf '\033[1;31merror:\033[0m %s\n' "$*" >&2; exit 1; }

(( EUID != 0 )) || die "run as your user, not root"
command -v pacman >/dev/null || die "pacman not found: this installs on CachyOS/Arch only"
[[ -t 0 ]] || die "needs a terminal: use bash <(curl …), not curl … | bash"

say "Installing git, fzf, python"
sudo pacman -S --needed --noconfirm git fzf python

if [[ -d "$DIR/.git" ]]; then
    say "Updating $DIR"
    git -C "$DIR" pull --ff-only
else
    say "Cloning $REPO into $DIR"
    mkdir -p "${DIR%/*}"
    git clone "$REPO" "$DIR"
fi

sysup="$DIR/scripts/.local/bin/sysup"
# No saved profile and no profile hostname in this hostname: ask (sysup would stop).
host=$(cat /etc/hostname 2>/dev/null || uname -n)
cfg=${SYSUP_CONFIG:-${XDG_CONFIG_HOME:-$HOME/.config}/sysup/config.toml}
if ! grep -qs '^profile *=' "$cfg"; then
    match=""
    for f in "$DIR"/profiles/*.toml; do
        h=$(sed -nE 's/^hostname *= *"([^"]*)".*/\1/p' "$f")
        [[ -n "$h" && "$host" == *"$h"* ]] && match=${f##*/}
    done
    if [[ -z "$match" ]]; then
        names=$(for f in "$DIR"/profiles/*.toml; do b=${f##*/}; printf '%s ' "${b%.toml}"; done)
        read -rp "Profile for '$host' (${names% }): " prof
        bash "$sysup" --profile "$prof"
    fi
fi

say "Running sysup --first-run"
exec bash "$sysup" --first-run
