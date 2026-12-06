#!/usr/bin/env bash
# One-shot install on a fresh CachyOS/Arch machine, from any shell (fish, zsh, bash):
#   curl -fsSL https://raw.githubusercontent.com/Viridjan/dots/main/install.sh | bash
# Clones the repo (HTTPS) to ~/Projects/dots or updates it, asks for the profile when none
# is saved, then runs `sysup --first-run` (which removes orphans and upgrades before it
# installs anything). Run it as your user (sysup calls sudo itself). Safe to re-run.
set -euo pipefail

say() { printf '\033[1;34m==>\033[0m %s\n' "$*"; }
die() { printf '\033[1;31merror:\033[0m %s\n' "$*" >&2; exit 1; }

# Numbered profile list from profiles/*.toml; Enter = the profile whose hostname matches.
pick_profile() {
    local dir=$1 host=$2 f name desc h n=0 def="" names=() ans
    for f in "$dir"/profiles/*.toml; do
        name=${f##*/}; name=${name%.toml}
        desc=$(python3 -c 'import sys,tomllib;print(tomllib.load(open(sys.argv[1],"rb")).get("description",""))' "$f")
        h=$(python3 -c 'import sys,tomllib;print(tomllib.load(open(sys.argv[1],"rb")).get("hostname",""))' "$f")
        n=$((n + 1)); names+=("$name")
        [[ -n "$h" && "$host" == *"$h"* ]] && def=$name
        printf '  %d) %-10s %s\n' "$n" "$name" "$desc"
    done
    while :; do
        read -rp "Profile for '$host'${def:+ [$def]}: " ans </dev/tty
        ans=${ans:-$def}
        [[ "$ans" =~ ^[0-9]+$ ]] && (( ans >= 1 && ans <= n )) && ans=${names[ans - 1]}
        [[ " ${names[*]} " == *" $ans "* && -n "$ans" ]] && { PROFILE=$ans; return; }
        echo "  type a number 1-$n or a name from the list"
    done
}

main() {
    local repo=${DOTS_REPO:-https://github.com/Viridjan/dots.git}
    local dir=${DOTS_DIR:-$HOME/Projects/dots}
    local cfg=${SYSUP_CONFIG:-${XDG_CONFIG_HOME:-$HOME/.config}/sysup/config.toml}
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
    if ! grep -qs '^profile *=' "$cfg"; then
        PROFILE=""
        say "Which machine is this?"
        pick_profile "$dir" "$(cat /etc/hostname 2>/dev/null || uname -n)"
        bash "$sysup" --profile "$PROFILE"
    fi

    # Asked once per machine (the answer is saved, also "no").
    if ! grep -qs '^features *=' "$cfg"; then
        local kde
        read -rp "Also install KDE Plasma next to niri (experimental, both at the login screen)? [y/N] " kde </dev/tty
        if [[ "$kde" == [yY]* ]]; then bash "$sysup" --feature kde on; else bash "$sysup" --feature kde off; fi
    fi

    say "Running sysup --first-run"
    exec bash "$sysup" --first-run </dev/tty
}

# Called on the last line, so a download cut short by curl runs nothing.
main "$@"
