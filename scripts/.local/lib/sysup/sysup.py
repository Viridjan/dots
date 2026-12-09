"""sysup's TOML side: repo lists + per-machine config → run plan, plus the small
config edits sysup's flags make. Stdlib only. Called by bash as
`python3 -B sysup.py <command> ...`; exit 2 = usage or config error (one line on stderr).

Commands:
  plan DIR                            write the run plan sysup reads
  preview                             show selections without changing config
  unused PLANDIR [DAYS]               unlisted / unused apps (default 60 days)
  unlisted PLANDIR                    source<TAB>name of explicit installs in no list
  report-name NAME                    name shown in this machine's reports ("" = anonymous)
  add WHERE SRC NAME [PROFILE]        WHERE: shared profile local remove ignore; SRC: paru flatpak
  choose PROFILE [DOTSET]             set this machine's profile (and dotfile set)
  feature NAME on|off                 turn an optional feature on/off for this machine (e.g. kde)
  report-url                          where failure reports go (empty = off)
  profiles                            profile picker rows (TSV: name description default-mark)
  first-run [start|done]              show or record setup progress
  status                              profile, features, one-time actions, last check
  menu ID...                          menu rows (TSV: id group label state description)
  once-done ID...                     stamp one-time actions done today
  once-skip ID                        mark a one-time action skipped
  account [NAME]                      print (or set) the GitHub account the repo menu lists
  repos                               repo menu rows (TSV: key group mark label)
  select-repos KEY... [--seen KEY...] save the repos to clone (projects.toml names, owner/name);
                                      --seen = every repo shown, so later additions start ticked
  wifi-read [DIR]                     saved wifi networks as JSON (run as root; secrets on stdout)
  wifi-write [DIR]                    JSON list on stdin → add/update NetworkManager keyfiles (root)
"""
import configparser
import copy
import datetime
import json
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import tomllib
import uuid
from dataclasses import dataclass, field
from pathlib import Path

# scripts/.local/lib/sysup/sysup.py → repo root (resolve() follows the stow link).
DOTS = Path(os.environ["SYSUP_DOTS"]) if os.environ.get("SYSUP_DOTS") else Path(__file__).resolve().parents[4]

DEFAULTS = {
    "profile": None,
    "dotset": None,
    "paru": {"add": [], "remove": []},
    "flatpak": {"add": [], "remove": []},
    "declined": {"paru": [], "flatpak": []},
    "ignored": {"paru": [], "flatpak": []},  # unlisted installs the audit stops reporting
    "once": {},
    "select": {},   # dotfiles / repos: subsets to deploy / clone; missing = all
    "first_run": None,  # date the first run finished; unset = bare `sysup` starts it
    "features": [],  # optional features on top of the profile's (e.g. kde: Plasma next to niri)
    "report": {},    # url: where failure reports go; "" = off (default: packages.toml [report] ntfy); name: shown in reports (default anonymous)
    "autostart": {"add": [], "remove": []},  # login commands on top of the repo + profile lists
    "display": {},  # text_scale (applied by the dotfiles deploy)
    "github": None,  # account the repo menu lists; unset = the gh login
}

# Menu groups, in display order.
GROUPS = ["packages", "health", "dotfiles", "launchers", "system", "apps", "accounts"]
# Every ID in sysup's MENU_ORDER: (group, label, description) for the menu and --status.
ACTIONS = {
    "sources": ("packages", "Refresh package sources", "Prepare paru, keys and package mirrors."),
    "install": ("packages", "Upgrade and install packages", "Upgrade packages, install configured lists, then clean package caches."),
    "services": ("system", "Enable system services", "Enable configured system/user services and ufw rules; may ask for sudo."),
    "snapper": ("system", "Configure filesystem snapshots", "Create the root Snapper configuration if absent."),
    "automount": ("system", "Configure disk automounting", "Choose partitions and confirm /etc/fstab changes; a backup is kept."),
    "optimize": ("system", "Apply system tuning", "Tune CPU/GPU performance, system services and the mirror timer."),
    "keyboard": ("system", "Configure keyboard layout", "Set the X11/XWayland keyboard to US international."),
    "kernels": ("packages", "Manage kernels", "Interactively install or remove kernels; the running kernel is protected."),
    "greeter": ("system", "Configure login screen", "Install and synchronize the DMS greeter configuration."),
    "keyring-pam": ("system", "Configure login keyring", "Add gnome-keyring integration to the greetd PAM configuration."),
    "nvidia-niri": ("system", "Apply niri NVIDIA VRAM fix", "Install the GLVidHeapReuseRatio=0 NVIDIA application profile for niri."),
    "install-scripts": ("apps", "Run custom installers", "Execute commands in .install-scripts.list; installers may download and run code."),
    "fish": ("apps", "Configure fish and tide", "Install tide and apply the configured shell theme."),
    "dms-plugins": ("apps", "Install DMS plugins", "Install plugins from the repository plugin list."),
    "export": ("dotfiles", "Save live settings to repository", "Copy live DMS overrides (not colors) into the repo; commit after."),
    "claude": ("apps", "Install Claude Code plugins", "Install Claude Code plugins, skills and MCP setup."),
    "caveman-code": ("apps", "Install caveman-code", "Install the npm command and refresh its local links."),
    "ollama": ("apps", "Download Ollama model", "Pull qwen3.5 and rebuild the Modelfile models (ollama-model feature)."),
    "repos": ("apps", "Clone selected repos", "Clone the repos chosen in the menu's repo list (projects.toml by default) into ~/Projects."),
    "vms": ("apps", "Prepare Windows virtual machine", "Create VM storage directories and download the Windows container image."),
    "launchers": ("launchers", "Maintain application launchers", "Remove Steam game launchers (Big Picture off) and stale app launchers."),
    "lostfiles": ("health", "Report files owned by no package", "Run pacreport --unowned-files (about a minute, report only)."),
    "lynis": ("health", "Run a Lynis security audit", "sudo lynis audit system: hardening index, warnings, suggestions (a few minutes, report only)."),
    "dotfiles-export": ("dotfiles", "Review and upload Git changes", "Review, stage, commit and push repo changes; each step asks for confirmation."),
    "stow-symlinks": ("dotfiles", "Refresh configuration links", "Refresh Stow/niri links. Conflicts stay unless --adopt was passed."),
    "dms-import": ("dotfiles", "Apply repository DMS settings", "Overwrite the live DMS overrides, including colors. No Git pull."),
    "audit": ("health", "Check system health", "Inspect packages, firmware, malware and database integrity."),
    "prune-unlisted": ("packages", "Uninstall unlisted apps", "Pick from every installed app no package list knows; nothing starts marked; marked ones are uninstalled (only if nothing needs them), the rest are offered again next time."),
    "orphan-removal": ("packages", "Remove orphan packages", "Remove unused dependencies. Also runs the system health check."),
    "rebuild": ("packages", "Rebuild affected packages", "Reinstall packages flagged by rebuild-detector or built for an old Python; holds excluded. Runs the health check."),
    "pacnew-merge": ("health", "Merge pending configuration files", "Review .pacnew files interactively with pacdiff. Runs the health check."),
    "git-identity": ("accounts", "Set Git name and email", "Set git user.name/email if unset."),
    "ssh-key": ("accounts", "Create SSH key and add it to GitHub", "ssh-keygen if missing, then gh ssh-key add if GitHub lacks it."),
    "fingerprint": ("accounts", "Enroll fingerprint", "Enroll a fingerprint with fprintd (needs the device)."),
    "fingerprint-delete": ("accounts", "Delete fingerprint", "Delete your enrolled fingerprints (needs the device)."),
    "fingerprint-reset": ("accounts", "Reset fingerprint", "Delete your enrolled fingerprints, then enroll again (needs the device and a terminal)."),
    "bitwarden": ("accounts", "Log in to Bitwarden", "Open Bitwarden if no account is logged in."),
    "wifi-export": ("accounts", "Save wifi passwords to Bitwarden", "Copy saved wifi networks into the Bitwarden note \"sysup wifi\" (needs bw login)."),
    "wifi-import": ("accounts", "Add wifi passwords from Bitwarden", "Add or update the networks in the Bitwarden note \"sysup wifi\" on this machine."),
    "yubikey-pin": ("accounts", "Set YubiKey FIDO PIN", "Set the YubiKey FIDO2 PIN (needs the key)."),
    "surface-secureboot": ("accounts", "Enroll linux-surface Secure Boot key", "Install linux-surface-secureboot-mok when Secure Boot is on."),
}
# One-time setup actions, stamped in [once].
ONCE = ["services", "snapper", "automount", "optimize", "keyboard", "greeter", "keyring-pam",
        "nvidia-niri", "install-scripts", "fish", "claude", "caveman-code", "dms-plugins", "ollama",
        "vms", "git-identity", "ssh-key", "fingerprint", "bitwarden", "yubikey-pin", "surface-secureboot"]
# Offered only when the profile has this feature.
ONCE_FEATURE = {"nvidia-niri": "nvidia", "ollama": "ollama-model", "vms": "windows-vm", "surface-secureboot": "linux-surface"}


class ConfigError(Exception):
    """A TOML file cannot be parsed or an argument is invalid; message says what to do."""


# ─── Repo + local config ─────────────────────────────────

def _toml(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        return tomllib.loads(path.read_text())
    except tomllib.TOMLDecodeError as e:
        raise ConfigError(f"{path} is not valid TOML ({e}) — fix or delete it") from None


@dataclass
class Repo:
    root: Path
    packages: dict = field(default_factory=dict)
    profiles: dict = field(default_factory=dict)
    projects: list = field(default_factory=list)
    dotsets: list = field(default_factory=list)

    def stow_pkgs(self, dotset, profile=None):
        """Stow packages in a set; profile-named dirs hold machine files, not packages.
        `<pkg>@<profile>` replaces `<pkg>` on that profile (alone if no `<pkg>`);
        variants for other profiles are skipped."""
        d = self.root / "dotsets" / str(dotset)
        if dotset in (None, "none") or not d.is_dir():
            return []
        # A symlinked dir is a renamed profile's old name (desktop → vj_desktop), not a package.
        names = [p.name for p in d.iterdir() if p.is_dir() and not p.is_symlink() and p.name not in self.profiles]
        mine = {n.split("@", 1)[0]: n for n in names if n.endswith(f"@{profile}")}
        return sorted(mine.get(n, n) for n in names if "@" not in n) \
            + sorted(v for b, v in mine.items() if b not in names)


def load_repo(dots: Path = DOTS) -> Repo:
    profiles = {p.stem: _toml(p) for p in sorted((dots / "profiles").glob("*.toml"))}
    sets = dots / "dotsets"
    return Repo(
        root=dots,
        packages=_toml(dots / "packages.toml"),
        profiles=profiles,
        projects=_toml(dots / "projects.toml").get("repo", []),
        dotsets=sorted(p.name for p in sets.iterdir() if p.is_dir()) if sets.is_dir() else [],
    )


def config_path() -> Path:
    if os.environ.get("SYSUP_CONFIG"):
        return Path(os.environ["SYSUP_CONFIG"])
    base = os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config"
    return Path(base) / "sysup/config.toml"


def load_local(path: Path | None = None) -> dict:
    """Full-shape config: file values over defaults, so callers never KeyError."""
    cfg = copy.deepcopy(DEFAULTS)
    for k, v in _toml(path or config_path()).items():
        if isinstance(cfg.get(k), dict) and isinstance(v, dict):
            cfg[k].update(v)
        else:
            cfg[k] = v
    return cfg


def _val(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float, datetime.date)):
        return v.isoformat() if isinstance(v, datetime.date) else str(v)
    if isinstance(v, list):
        return "[" + ", ".join(_val(x) for x in v) + "]"
    if isinstance(v, dict):
        raise ValueError("nested tables deeper than one level are not supported")
    # JSON strings are valid TOML basic strings, except a raw DEL (TOML rejects it)
    return json.dumps(str(v), ensure_ascii=False).replace("\x7f", "\\u007f")


def _key(k) -> str:
    return k if re.fullmatch(r"[A-Za-z0-9_-]+", k) else json.dumps(k, ensure_ascii=False).replace("\x7f", "\\u007f")


def dumps(d: dict) -> str:
    """Minimal TOML writer: top-level scalars, then one level of tables. None is omitted."""
    out = [f"{_key(k)} = {_val(v)}" for k, v in d.items() if v is not None and not isinstance(v, dict)]
    for k, v in d.items():
        if isinstance(v, dict):
            out += ["", f"[{_key(k)}]"] + [f"{_key(sk)} = {_val(sv)}" for sk, sv in v.items() if sv is not None]
    return "\n".join(out) + "\n"


# sysup rewrites the whole file, so hand-written comments would vanish without notice.
CONFIG_HEADER = "# Written by sysup (sysup --pkg/--feature/--profile...). Values edited by hand stay; comments are not kept.\n"


def save_local(cfg: dict, path: Path | None = None) -> None:
    path = path or config_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".config.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as f:
            f.write(CONFIG_HEADER + dumps(cfg))
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def migrate_config() -> str:
    """Move the pre-sysup config (~/.config/vjupdate/config.toml) once.
    vj's [last] ticks become [select]; other [last] keys are dropped."""
    new = config_path()
    if os.environ.get("SYSUP_CONFIG") or new.exists():
        return ""
    old = new.parent.parent / "vjupdate/config.toml"
    if not old.exists():
        return ""
    raw = _toml(old)
    last = raw.pop("last", {})
    sel = {k: last[k] for k in ("dotfiles", "repos") if k in last}
    if sel:
        raw["select"] = sel
    cfg = copy.deepcopy(DEFAULTS)
    for k, v in raw.items():
        if isinstance(cfg.get(k), dict) and isinstance(v, dict):
            cfg[k].update(v)
        else:
            cfg[k] = v
    save_local(cfg, new)
    old.unlink()
    return f"moved {old} → {new}"


def add_to_list(path: Path, section: str, name: str) -> None:
    """Append name to `[section] install` in a hand-written TOML file, keeping its
    comments. Writes only if the result parses and contains the name."""
    text = path.read_text() if path.exists() else ""
    try:
        if name in tomllib.loads(text).get(section, {}).get("install", []):
            return
    except tomllib.TOMLDecodeError:
        pass   # the post-edit parse check below reports it
    head = re.search(rf"^\[{re.escape(section)}\][ \t]*$", text, re.M)
    item = json.dumps(name)
    if not head:
        new = text.rstrip("\n") + f"\n\n[{section}]\ninstall = [\n    {item},\n]\n"
    else:
        nxt = re.compile(r"^\[", re.M).search(text, head.end())
        end = nxt.start() if nxt else len(text)
        key = re.compile(r"^install[ \t]*=[ \t]*\[", re.M).search(text, head.end(), end)
        if not key:
            new = text[:head.end()] + f"\ninstall = [{item}]" + text[head.end():]
        elif (rest := text[key.end():].split("\n", 1)[0].strip()) == "" or rest.startswith("#"):
            close = re.compile(r"^\][ \t]*$", re.M).search(text, key.end())  # multi-line array
            if not close:
                raise ConfigError(f"{path}: cannot find the end of [{section}] install")
            new = text[:close.start()] + f"    {item},\n" + text[close.start():]
        else:
            new = text[:key.end()] + f"{item}, " + text[key.end():]
    try:
        ok = name in tomllib.loads(new).get(section, {}).get("install", [])
    except tomllib.TOMLDecodeError:
        ok = False
    if not ok:
        raise ConfigError(f"{path}: could not add {name} to [{section}] install — edit it by hand")
    tmp = path.with_name(path.name + ".tmp")   # a cut-off write must not truncate the repo list
    tmp.write_text(new)
    os.replace(tmp, path)


def valid_choice(cfg: dict, repo: Repo) -> bool:
    return cfg.get("profile") in repo.profiles and (cfg.get("dotset") == "none" or cfg.get("dotset") in repo.dotsets)


def host_profile(repo: Repo, host: str):
    """First profile whose `hostname` is a substring of host."""
    for name, prof in repo.profiles.items():
        if prof.get("hostname") and prof["hostname"].lower() in host.lower():
            return name
    return None


# ─── Resolution + run plan ───────────────────────────────

def _uniq(items):
    return list(dict.fromkeys(items))


def feature_pkgs(repo: Repo, cfg: dict, src: str) -> list:
    """Packages of every active feature: packages.toml [feature.<name>] paru/flatpak."""
    sets = repo.packages.get("feature", {})
    return [p for f in features(repo, cfg) for p in sets.get(f, {}).get(src, [])]


def resolve(repo: Repo, cfg: dict) -> dict:
    """install = repo + profile + feature sets + local add − local remove − declined − skip."""
    prof = repo.profiles.get(cfg.get("profile"), {})
    pk = repo.packages
    skip = pk.get("paru", {}).get("skip", [])
    out = {}
    for src in ("paru", "flatpak"):
        # profile [paru].drop: shared packages this profile doesn't want (Plancia: vesktop-bin).
        drop = (set(cfg[src]["remove"]) | set(cfg["declined"][src]) | (set(skip) if src == "paru" else set())
                | set(prof.get(src, {}).get("drop", [])))
        wanted = (pk.get(src, {}).get("install", []) + prof.get(src, {}).get("install", [])
                  + feature_pkgs(repo, cfg, src) + cfg[src]["add"])
        out[f"{src}_install"] = [p for p in _uniq(wanted) if p not in drop]
    # Repo removes are conflict swaps (pacman -Rdd); local removes are demoted
    # to dependencies, so anything still required stays (pacman -D --asdeps).
    # A package this machine installs is never force-removed: brightnessctl sat in
    # the shared remove list and the Surface profile, so every run removed it.
    out["paru_remove"] = [p for p in _uniq(pk.get("paru", {}).get("remove", [])) if p not in out["paru_install"]]
    # [paru].drop: uninstalled only when nothing needs them (demoted the same way), never
    # a package this machine installs (2026-12-08: Hyprland/Sway, user: "nothing required").
    out["paru_demote"] = [p for p in _uniq(cfg["paru"]["remove"] + pk.get("paru", {}).get("drop", [])
                                           + prof.get("paru", {}).get("drop", []))
                          if p not in out["paru_install"] or p in cfg["paru"]["remove"]]
    flatpak = pk.get("flatpak", {})
    migrations = flatpak.get("replace", {})
    out["flatpak_remove"] = []
    retiring = [app for app in _uniq(flatpak.get("remove", []) + list(migrations))
                if app not in out["flatpak_install"]]
    for app in retiring:
        if app in migrations:
            backend, sep, replacement = migrations[app].partition(":")
            if backend not in ("paru", "flatpak") or not sep or not replacement or any(c.isspace() for c in replacement):
                raise ConfigError(f"invalid replacement for {app}: expected paru:NAME or flatpak:ID")
            if backend == "flatpak" and replacement in retiring:
                raise ConfigError(f"Flatpak {app} needs {replacement}, which is scheduled for removal")
            out["flatpak_remove"].append(f"{app}\t{backend}\t{replacement}")
        else:
            out["flatpak_remove"].append(app)
    out["ignore"] = _uniq(cfg["ignored"]["paru"] + cfg["ignored"]["flatpak"])
    out["paru_hold"] = list(pk.get("paru", {}).get("hold", []))
    out["paru_pin"] = list(pk.get("paru", {}).get("pin", []))
    out["paru_skip"] = list(skip)
    # Lists with no local overrides: repo + profile, deduped.
    for key, (src, fld) in {"systemd_enable": ("systemd", "enable"), "systemd_user": ("systemd", "user"),
                            "npm_install": ("npm", "install"), "uv_install": ("uv", "install"),
                            "ufw_allow": ("ufw", "allow")}.items():
        out[key] = _uniq(pk.get(src, {}).get(fld, []) + prof.get(src, {}).get(fld, []))
    # Login commands (niri spawn-sh-at-startup): repo + profile + local add − local remove.
    auto = cfg["autostart"]
    out["autostart"] = [c for c in _uniq(pk.get("autostart", {}).get("apps", [])
                                         + prof.get("autostart", {}).get("apps", []) + auto["add"])
                        if c not in auto["remove"]]
    return out


def features(repo: Repo, cfg: dict) -> list:
    """The profile's features plus this machine's own (local `features`)."""
    return _uniq(repo.profiles.get(cfg.get("profile"), {}).get("features", []) + cfg["features"])


def report_url(repo: Repo, cfg: dict) -> str:
    """Failure-report topic: local [report] url (may be "" = off) over packages.toml [report] ntfy."""
    return cfg["report"].get("url", repo.packages.get("report", {}).get("ntfy", ""))


def default_repos(repo: Repo, cfg: dict) -> set:
    """projects.toml names cloned without a repo-menu choice: all with feature all-repos
    (desktop, surface), else only dots (2026-12-08: Plancia gets the dots repo only)."""
    names = {p["name"] for p in repo.projects}
    return names if "all-repos" in features(repo, cfg) else names & {"dots"}


def selected_projects(repo: Repo, cfg: dict, repos_selected, repos_seen) -> tuple:
    # projects.toml entries added after the last repo-menu save (not in seen) count as selected.
    dflt = default_repos(repo, cfg)
    projects = [p for p in repo.projects if repos_selected is None and p["name"] in dflt
                or p["name"] in (repos_selected or [])
                or repos_seen is not None and p["name"] not in repos_seen and p["name"] in dflt]
    picked = [(s.split("/", 1)[1], GH_URL.format(s)) for s in repos_selected or [] if "/" in s]
    repo_entries = [(p["name"], p["url"]) for p in projects] + picked
    clone_destinations = {}
    for name, url in repo_entries:
        if not re.fullmatch(r"[a-zA-Z0-9._-]+", name) or name in (".", ".."):
            raise ConfigError(f"invalid project directory: {name}")
        if clone_destinations.setdefault(name, url) != url:
            raise ConfigError(f"selected repositories share a clone directory: {name}")
    return projects, clone_destinations


def _grid(title: str, names: list, width: int) -> list:
    """One table: a title rule with the count, then the names in as many columns as fit."""
    if not names:
        return []
    col = max(map(len, names)) + 2
    ncols = max(1, (width - 2) // col)
    nrows = -(-len(names) // ncols)
    out = [f"── {title} ({len(names)}) " + "─" * max(0, width - len(title) - len(str(len(names))) - 7)]
    for r in range(nrows):
        out.append("  " + "".join(n.ljust(col) for n in names[r::nrows]).rstrip())
    return out + [""]


def _table(title: str, header: tuple, rows: list, width: int) -> list:
    """One table with aligned columns (rows are tuples)."""
    if not rows:
        return []
    w = [max(len(str(x)) for x in col) for col in zip(header, *rows)]
    line = lambda r: "  " + "  ".join(str(x).ljust(n) for x, n in zip(r, w)).rstrip()
    out = [f"── {title} ({len(rows)}) " + "─" * max(0, width - len(title) - len(str(len(rows))) - 7),
           line(header), "  " + "  ".join("─" * n for n in w)]
    return out + [line(r) for r in rows] + [""]


def usage_types(*files: Path) -> dict:
    """{name: heading} from the `# Heading` comment above each item of every `install = [`
    array (the usage groups in packages.toml and the profiles). First comment line wins."""
    out = {}
    for f in files:
        if not f.exists():
            continue
        head, inside, prev_comment = "Other", False, False
        for line in f.read_text().splitlines():
            t = line.strip()
            if re.match(r"install\s*=\s*\[", t):
                inside, head = True, "Other"
            elif inside and t.startswith("]"):
                inside = False
            elif inside and t.startswith("#"):
                text = t.lstrip("# ").strip()
                # A block's first line is the heading; `# pkg: why` and `# app.id …` are item notes.
                if not prev_comment and text and not (text[0].islower() and re.match(r"[\w.+@-]+:\s|\S*\.\S*\s", text)):
                    head = re.split(r"\s+[—(-]\s*|:\s|\s*\(", text, maxsplit=1)[0] or head
                prev_comment = True
                continue
            elif inside:
                for name in re.findall(r'"([^"]+)"', t.split("#", 1)[0]):
                    out.setdefault(name, head)
            prev_comment = False
    return out


def preview_text(plan: Path, profile: str, dotset: str, feats: list, width: int = 100,
                 groups: dict | None = None, installed: set | None = None) -> str:
    """`sysup --plan`: the resolved plan as one table per use (install, remove, services...).
    Removal lists show only what is installed now (`installed`): the rest is a blocklist
    that changes nothing on this machine."""
    rd = lambda n: [r for r in (plan / f"{n}.list").read_text().splitlines() if r] if (plan / f"{n}.list").exists() else []
    out = [f"Profile: {profile}   Dotfiles: {dotset}", f"Features: {', '.join(feats) or 'none'}", ""]
    groups = groups or {}
    by = {}
    for n in rd("paru-install") + rd("flatpak-install"):
        by.setdefault(groups.get(n, "Added on this machine"), []).append(n)
    for head in sorted(by, key=lambda h: (h == "Added on this machine", h.lower())):
        out += _grid(head, sorted(by[head]), width)
    tools = [(n, "npm") for n in rd("npm-install")] + [(n, "uv") for n in rd("uv-install")]
    out += _table("Command-line tools", ("tool", "installer"), tools, width)
    installed = installed_names() if installed is None else installed
    out += _grid("To uninstall now: pacman, forced (conflicts, retired apps)",
                 sorted(n for n in rd("paru-remove") if n in installed), width)
    out += _grid("To uninstall now: pacman, only if nothing needs them",
                 sorted(n for n in rd("paru-demote") if n in installed), width)
    flat = [r.split("\t") for r in rd("flatpak-remove") if r.split("\t")[0] in installed]
    out += _table("To uninstall now: flatpak", ("app", "after this is installed"),
                  [(r[0], ":".join(r[1:]) or "—") for r in flat], width)
    out += _grid("System services enabled", rd("systemd-enable"), width)
    out += _grid("User services enabled", rd("systemd-user"), width)
    out += _grid("Dotfile packages linked", rd("stow"), width)
    out += _table("Repositories cloned into ~/Projects", ("name", "url"),
                  [tuple(r.split("\t", 1)) if "\t" in r else (r.rsplit("/", 1)[-1].removesuffix(".git"), r)
                   for r in rd("projects")], width)
    return "\n".join(out).rstrip() + "\n"


def write_plan(repo: Repo, cfg: dict, outdir: Path, stow_selected=None, repos_selected=None,
               repos_seen=None) -> None:
    """The list files sysup reads, plus a sourceable `env`."""
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    r = resolve(repo, cfg)
    dotset = cfg.get("dotset")
    stow = repo.stow_pkgs(dotset, cfg.get("profile"))
    if stow_selected is not None:   # selections name the base package
        stow = [p for p in stow if p.split("@", 1)[0] in stow_selected]
    projects, clone_destinations = selected_projects(repo, cfg, repos_selected, repos_seen)
    # Audit membership ignores [declined]: a declined package is still known.
    prof = repo.profiles.get(cfg.get("profile"), {})
    known = _uniq([p for src in ("paru", "flatpak")
                   for p in (repo.packages.get(src, {}).get("install", [])
                             + prof.get(src, {}).get("install", []) + feature_pkgs(repo, cfg, src)
                             + cfg[src]["add"] + repo.packages.get(src, {}).get("keep", []))])
    files = {
        "known-packages.list": known,
        "paru-install.list": r["paru_install"], "paru-remove.list": r["paru_remove"],
        "paru-hold.list": r["paru_hold"], "paru-pin.list": r["paru_pin"], "paru-skip.list": r["paru_skip"],
        "paru-demote.list": r["paru_demote"], "ignore.list": r["ignore"],
        "systemd-enable.list": r["systemd_enable"], "systemd-user.list": r["systemd_user"],
        "npm-install.list": r["npm_install"], "uv-install.list": r["uv_install"],
        "ufw-allow.list": r["ufw_allow"],
        "flatpak-install.list": r["flatpak_install"], "flatpak-remove.list": r["flatpak_remove"],
        "projects.list": [f"{name}\t{url}" for name, url in clone_destinations.items()], "stow.list": stow,
        "project-builds.list": [f'{p["name"]}\t{p["build"]}' for p in projects if p.get("build")],
    }
    for name, items in files.items():
        (outdir / name).write_text("".join(f"{i}\n" for i in items))
    # Included by config.kdl as cfg/autostart.kdl; json.dumps escapes " and \\ the KDL way.
    (outdir / "autostart.kdl").write_text("// Generated by sysup from [autostart] (packages.toml, profile, local config).\n"
        + "".join(f"spawn-sh-at-startup {json.dumps(c, ensure_ascii=False)}\n" for c in r["autostart"]))
    set_dir = "" if dotset in (None, "none") else str(repo.root / "dotsets" / dotset)
    env = {"SYSUP_PROFILE": cfg.get("profile") or "", "SYSUP_DOTSET": dotset or "none",
           "SYSUP_DOTSET_DIR": set_dir, "SYSUP_FEATURES": " ".join(features(repo, cfg)),
           "SYSUP_TEXT_SCALE": str(cfg["display"].get("text_scale", "")),
           # Failure reports (ntfy topic); a local `[report] url = ""` turns them off.
           "SYSUP_REPORT_URL": report_url(repo, cfg),
           "SYSUP_REPORT_NAME": str(cfg["report"].get("name", "")),  # reports are anonymous unless set
           # profile set_hostname: the services action makes it this machine's hostname
           "SYSUP_SET_HOSTNAME": str(repo.profiles.get(cfg.get("profile"), {}).get("set_hostname", ""))}
    (outdir / "env").write_text("".join(f"{k}={shlex.quote(v)}\n" for k, v in env.items()))


# Renamed profiles: a local config naming the old one is moved to the new name.
PROFILE_RENAMES = {"desktop": "vj_desktop"}  # 2026-12-08


def effective(repo: Repo, persist=True) -> dict:
    """Local config with profile/dotset filled from the hostname when unset or stale."""
    cfg = load_local()
    new = PROFILE_RENAMES.get(cfg.get("profile"))
    if new and new in repo.profiles:
        cfg["profile"] = new
        if persist:
            raw = load_local()
            raw["profile"] = new
            save_local(raw)
    if not valid_choice(cfg, repo):
        host = os.environ.get("HOSTNAME") or socket.gethostname()
        name = host_profile(repo, host)
        if not name:
            raise ConfigError(f"no profile for host '{host}' — run 'sysup --profile NAME' "
                              f"({', '.join(repo.profiles)})")
        cfg["profile"] = name
        cfg["dotset"] = repo.profiles[name].get("dotset", "none")
        if cfg["dotset"] not in repo.dotsets:
            cfg["dotset"] = "none"
    return cfg


# ─── Unlisted / unused apps (report only) ────────────────
# Usage comes from DankMaterialShell, which already records it:
#   appusage.json  last launch per desktop ID (DMS launcher only)
#   wellbeing/db   focused seconds per window app_id per day (all windows)

STATE = Path.home() / ".local/state/DankMaterialShell"
DAY = re.compile(rb'\{"date":"(\d{4}-\d{2}-\d{2})","active":\d+,"apps":(\{[^{}]*\})\}')


def _run(*cmd) -> list:
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.split()


def installed_names() -> set:
    """Every installed pacman package (exact names, not providers) and flatpak app."""
    found = set()
    for cmd in (["pacman", "-Qq"], ["flatpak", "list", "--app", "--columns=application"]):
        try:
            found |= set(subprocess.run(cmd, capture_output=True, text=True, timeout=30).stdout.split())
        except (OSError, subprocess.SubprocessError):
            pass
    return found


def detect_explicit() -> dict:
    """{name: source} for explicitly installed pacman packages and flatpak apps."""
    found = {}
    for src, cmd in (("paru", ["pacman", "-Qeq"]), ("flatpak", ["flatpak", "list", "--app", "--columns=application"])):
        try:
            found |= dict.fromkeys(subprocess.run(cmd, capture_output=True, text=True, timeout=30).stdout.split(), src)
        except (OSError, subprocess.SubprocessError):
            pass
    return found


def last_seen(state: Path = STATE) -> tuple:
    """({lowercased id: unix seconds}, first tracked day or None)."""
    seen = {}

    def put(key, t):
        k = key.lower()
        seen[k] = max(seen.get(k, 0), t)

    try:
        rank = json.loads((state / "appusage.json").read_text()).get("appUsageRanking", {})
    except (OSError, ValueError):
        rank = {}
    for key, v in rank.items():
        put(key, v.get("lastUsed", 0) / 1000)
    first = None
    try:
        # ponytail: regex over the BoltDB file instead of a bolt reader; values
        # are plain JSON. Breaks if DMS changes the record shape → empty result.
        raw = (state / "wellbeing/db").read_bytes()
    except OSError:
        raw = b""
    for date, apps_json in DAY.findall(raw):
        day = time.mktime(time.strptime(date.decode(), "%Y-%m-%d")) + 86399
        first = min(first or date.decode(), date.decode())
        for app in json.loads(apps_json):
            put(app, day)
    return seen, first


def desktop_keys(path: Path) -> set | None:
    """Names a window or launcher entry may use for this app. None if hidden;
    empty for terminal apps (they never get their own window)."""
    keys = {path.stem, path.stem.rsplit(".", 1)[-1]}  # org.gnome.Nautilus → Nautilus
    try:
        lines = path.read_text(errors="replace").splitlines()
    except OSError:  # dangling link or vanished file
        return None
    for line in lines:
        if line.startswith("[") and line != "[Desktop Entry]":
            break
        k, _, v = line.partition("=")
        v = v.strip()
        if (k == "NoDisplay" and v.lower() == "true") or (k == "Hidden" and v.lower() == "true"):
            return None
        if k == "Terminal" and v.lower() == "true":
            return set()
        if k == "StartupWMClass":
            keys.add(v)
        if k == "Exec" and v.split() and Path(v.split()[0]).name != "flatpak":
            keys.add(Path(v.split()[0]).name)
    return {k.lower() for k in keys}


def apps() -> dict:
    """{package or flatpak ID: keys} for everything with a visible launcher."""
    out = {}
    explicit = _run("pacman", "-Qeq")
    for line in subprocess.run(["pacman", "-Ql", *explicit] if explicit else ["true"],
                               capture_output=True, text=True, check=True).stdout.splitlines():
        pkg, _, f = line.partition(" ")
        p = Path(f)
        if p.parent == Path("/usr/share/applications") and p.suffix == ".desktop":
            keys = desktop_keys(p)
            if keys is not None:
                out.setdefault(pkg, set()).update(keys | ({pkg} if keys else set()))
    try:
        fl = _run("flatpak", "list", "--app", "--columns=application")
    except (OSError, subprocess.CalledProcessError):
        fl = []
    for app in fl:
        keys = {app.lower(), app.rsplit(".", 1)[-1].lower()}
        for root in ("/var/lib/flatpak", str(Path.home() / ".local/share/flatpak")):
            d = Path(root, "exports/share/applications", app + ".desktop")
            if d.exists():
                keys |= desktop_keys(d) or set()
        out[app] = keys
    return out


def listed_names(plan: Path) -> set:
    """Every package/flatpak name a plan list mentions (installed, removed, ignored...)."""
    listed = set()
    for name in ("known-packages.list", "paru-install.list", "paru-skip.list", "paru-remove.list", "paru-demote.list",
                 "flatpak-install.list", "flatpak-remove.list", "ignore.list"):
        try:
            listed |= set((plan / name).read_text().split())
        except OSError:
            pass
    return listed


def unlisted_rows(plan: Path, explicit=None) -> list:
    """`source<TAB>name` for each explicit install no list mentions (prune-unlisted action)."""
    explicit = detect_explicit() if explicit is None else explicit
    listed = listed_names(plan)
    return [f"{src}\t{n}" for n, src in sorted(explicit.items()) if n not in listed]


def report(plan: Path, days: int, now: float | None = None, installed=None, seen=None, explicit=None) -> list:
    """Lines to print; empty when nothing to report. `explicit`: every explicitly
    installed package/flatpak (unlisted check); `installed`: apps with a launcher."""
    installed = apps() if installed is None else installed
    explicit = set(detect_explicit()) if explicit is None else explicit
    seen, first = last_seen() if seen is None else seen
    now = time.time() if now is None else now
    listed = listed_names(plan)
    lines = []
    unlisted = sorted(a for a in explicit if a not in listed)
    if unlisted:
        lines.append(f"{len(unlisted)} installed but in no package list: " + " ".join(unlisted))
    cutoff = now - days * 86400
    if not first or time.mktime(time.strptime(first, "%Y-%m-%d")) > cutoff:
        # Launcher data alone misses keybind/autostart launches: wait for a full window.
        ready = time.strftime("%Y-%m-%d", time.localtime(
            (time.mktime(time.strptime(first, "%Y-%m-%d")) if first else now) + days * 86400))
        lines.append(f"Unused-app check starts {ready} (needs {days} days of DMS window tracking)")
        return lines
    idle = []
    for app, keys in sorted(installed.items()):
        if not keys:
            continue  # terminal app: not trackable
        t = max(seen.get(k, 0) for k in keys)
        if t < cutoff:
            idle.append(f"{app} ({time.strftime('%Y-%m-%d', time.localtime(t)) if t else 'never'})")
    if idle:
        lines.append(f"Not used in {days} days (last seen): " + ", ".join(idle))
    return lines


# ─── Status ──────────────────────────────────────────────

def last_check(path=None, now=None) -> str:
    """One line summarising the last `sysup --check` (last-check.tsv), or ""."""
    path = Path(path or Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state") / "dots/last-check.tsv")
    try:
        lines, mtime = path.read_text().splitlines(), path.stat().st_mtime
    except OSError:
        return ""
    rows = dict(line.split("\t", 1) for line in lines if "\t" in line)
    failed = [n for n, st in rows.items() if st == "fail"]
    warns = int(rows.get("@warnings", "0") or 0)
    days = int(((now or time.time()) - mtime) // 86400)
    age = "today" if days <= 0 else f"{days}d ago"
    if failed:
        return f"check {age}: {len(failed)} failed ({', '.join(failed[:3])})"
    if warns:
        return f"check {age}: {warns} warning{'' if warns == 1 else 's'}"
    return f"check {age}: ok"


def once_tasks(repo: Repo, cfg: dict) -> list:
    have = set(features(repo, cfg))
    return [(i, ACTIONS[i][1]) for i in ONCE if ONCE_FEATURE.get(i) in (None, *have)]


def once_state(cfg: dict, i: str) -> str:
    v = cfg["once"].get(i)
    return "never run" if v is None else "skipped" if v == "skip" else f"done {v}"


def menu_rows(repo: Repo, cfg: dict, ids) -> list:
    """TSV rows id, group, label, state, description for the sysup menu, by GROUPS then MENU_ORDER."""
    unknown = [i for i in ids if i not in ACTIONS]
    if unknown:
        raise ConfigError(f"no menu entry for: {' '.join(unknown)}")
    have = set(features(repo, cfg))
    return ["\t".join((i, *ACTIONS[i][:2], once_state(cfg, i) if i in ONCE else "", ACTIONS[i][2]))
            for i in sorted(ids, key=lambda i: GROUPS.index(ACTIONS[i][0]))
            if ONCE_FEATURE.get(i) in (None, *have)]


def actions_table(ids) -> list:
    """Help text: action IDs by group, one per row with its label (needs no config)."""
    width = max(len(i) for i in ids)
    out = []
    for g in GROUPS:
        rows = [f"    {i.ljust(width)}  {ACTIONS[i][1]}" for i in ids if ACTIONS.get(i, ("",))[0] == g]
        out += [f"  {g}:", *rows] if rows else []
    return out + [f"    {i}" for i in ids if i not in ACTIONS]


def status_lines(repo: Repo, cfg: dict) -> list:
    out = [f"profile: {cfg['profile']}   dotset: {cfg['dotset']}",
           f"features: {' '.join(features(repo, cfg)) or '-'}", "", "one-time actions (sysup --actions ID):"]
    width = max(len(i) for i in ONCE)
    for i, label in once_tasks(repo, cfg):
        state = once_state(cfg, i)
        out.append(f"  {i.ljust(width)}  {state.ljust(16)} {label}")
    chk = last_check()
    if chk:
        out += ["", chk]
    return out


# ─── Repo menu ───────────────────────────────────────────
# Choices: projects.toml entries (by name) + repos of one GitHub account (by
# owner/name), saved as [select] repos. Missing selection = all of projects.toml.

GH_URL = "git@github.com:{}.git"
_ACCOUNT = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})")
_OWNER_NAME = re.compile(r"[A-Za-z0-9-]+/[A-Za-z0-9._-]+")


def github_account(cfg: dict) -> str:
    if cfg.get("github"):
        return cfg["github"]
    try:
        return subprocess.run(["gh", "api", "user", "--jq", ".login"], capture_output=True,
                              text=True, check=True, timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def gh_repos(account: str) -> list:
    """Non-archived repos of ACCOUNT: [(owner/name, description)]. Raises ConfigError."""
    try:
        out = subprocess.run(["gh", "repo", "list", account, "--limit", "1000", "--no-archived",
                              "--json", "nameWithOwner,description"],
                             capture_output=True, text=True, check=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError) as e:
        detail = getattr(e, "stderr", "") or str(e)
        raise ConfigError(f"gh repo list {account} failed: {detail.strip().splitlines()[-1] if detail.strip() else e}")
    return sorted((r["nameWithOwner"], r.get("description") or "") for r in json.loads(out))


def repo_rows(repo: Repo, cfg: dict, listing, home: Path | None = None) -> list:
    """TSV rows key, group, mark (x/blank), label. listing = gh_repos() result or a
    ConfigError (shown as one unselectable row)."""
    home = home or Path.home() / "Projects"
    sel, seen = cfg["select"].get("repos"), cfg["select"].get("repos_seen")
    def new(key):  # added since the last save: ticked
        return seen is not None and key not in seen
    def label(name, desc):
        return f"{name}{'  (cloned)' if (home / name).is_dir() else ''}{'  — ' + desc if desc else ''}"
    dflt = default_repos(repo, cfg)
    rows = [("\t".join((p["name"], "projects.toml", "x" if p["name"] in (sel or []) or (sel is None or new(p["name"])) and p["name"] in dflt else " ",
                        label(p["name"], p.get("build") and "builds" or ""))))
            for p in repo.projects]
    acct = f"github: {github_account(cfg) or '?'}"
    if isinstance(listing, ConfigError):
        return rows + ["\t".join(("", acct, " ", f"(not listed: {listing})"))]
    listed = {m[1].lower() for p in repo.projects
              if (m := re.search(r"github\.com[:/](.+?)(?:\.git)?/?$", p["url"]))}
    return rows + ["\t".join((nwo, acct, "x" if nwo in (sel or []) or new(nwo) or sel is None and (home / nwo.split("/", 1)[1]).is_dir() else " ", label(nwo.split("/", 1)[1], desc)))
                   for nwo, desc in listing if nwo.lower() not in listed]


def select_repos(repo: Repo, keys, seen=None) -> None:
    names = {p["name"] for p in repo.projects}
    bad = [k for k in [*keys, *(seen or [])] if k not in names and not _OWNER_NAME.fullmatch(k)]
    if bad:
        raise ConfigError(f"not a projects.toml name or owner/name: {' '.join(bad)}")
    cfg = load_local()
    cfg["select"]["repos"] = list(dict.fromkeys(keys))
    if seen is not None:
        cfg["select"]["repos_seen"] = list(dict.fromkeys([*seen, *keys]))
    selected_projects(repo, effective(repo, persist=False), cfg["select"]["repos"],
                      cfg["select"].get("repos_seen"))
    save_local(cfg)


# ─── CLI ─────────────────────────────────────────────────

def _once_ids(ids) -> list:
    known = set(ONCE)
    return [i for i in ids if i in known]


def cmd_add(where: str, src: str, name: str, profile: str = "") -> None:
    if src not in ("paru", "flatpak"):
        raise ConfigError(f"source must be paru or flatpak, not '{src}'")
    if where in ("shared", "profile"):
        if where == "profile" and not profile:
            raise ConfigError("no profile chosen — run: sysup --profile NAME")
        path = DOTS / "packages.toml" if where == "shared" else DOTS / "profiles" / f"{profile}.toml"
        if not path.exists():
            raise ConfigError(f"{path} does not exist")
        add_to_list(path, src, name)
        return
    if where == "remove" and src == "flatpak":
        raise ConfigError("local remove (demote) is for pacman packages only")
    cfg = load_local()
    target = {"local": cfg[src]["add"], "remove": cfg[src]["remove"],
              "ignore": cfg["ignored"][src]}.get(where)
    if target is None:
        raise ConfigError(f"unknown target '{where}' (shared profile local remove ignore)")
    if name not in target:
        target.append(name)
        save_local(cfg)


# ─── Wifi networks (NetworkManager keyfiles) ─────────────────────────────
# wifi-read/wifi-write run as root; secrets go through stdin/stdout only.
NM_DIR = "/etc/NetworkManager/system-connections"
WIFI_KEY_MGMT = ("", "wpa-psk", "sae")  # "" = open; WEP (none) and 802.1x (wpa-eap) are not synced
_GK_UNESC = {"s": " ", "n": "\n", "t": "\t", "r": "\r", "\\": "\\"}


def _gk_unescape(v: str) -> str:
    return re.sub(r"\\(.)", lambda m: _GK_UNESC.get(m.group(1), m.group(0)), v)


def _gk_escape(v: str) -> str:
    v = v.replace("\\", "\\\\").replace("\n", "\\n").replace("\t", "\\t").replace("\r", "\\r")
    return "\\s" + v[1:] if v.startswith(" ") else v


def _keyfile() -> configparser.ConfigParser:
    cp = configparser.ConfigParser(interpolation=None, delimiters=("=",), strict=False,
                                   comment_prefixes=("#",))
    cp.optionxform = str  # keys are case-sensitive
    return cp


def _ssid(raw: str) -> str:
    raw = _gk_unescape(raw)
    if re.fullmatch(r"(\d+;)+\d*", raw):  # byte-list form: 118;106;...
        return bytes(int(b) for b in raw.split(";") if b).decode("utf-8", "replace")
    return raw


def _wifi_files(d: Path):
    """(path, parser, ssid) for every infrastructure wifi keyfile in d."""
    for path in sorted(d.glob("*.nmconnection")):
        cp = _keyfile()
        try:
            cp.read(path, encoding="utf-8")
        except (configparser.Error, UnicodeDecodeError) as e:
            print(f"skipped {path.name}: {e.__class__.__name__}", file=sys.stderr)
            continue
        if cp.get("connection", "type", fallback="") not in ("wifi", "802-11-wireless"):
            continue
        if cp.get("wifi", "mode", fallback="infrastructure") != "infrastructure":
            continue  # own hotspot / ad-hoc
        ssid = _ssid(cp.get("wifi", "ssid", fallback=""))
        if ssid:
            yield path, cp, ssid


def wifi_read(d: Path) -> list:
    out, seen = [], set()
    for _, cp, ssid in _wifi_files(d):
        if ssid in seen:
            continue
        km = cp.get("wifi-security", "key-mgmt", fallback="")
        psk = _gk_unescape(cp.get("wifi-security", "psk", fallback=""))
        if km not in WIFI_KEY_MGMT:
            print(f"skipped {ssid}: key-mgmt {km} not synced", file=sys.stderr)
            continue
        if km and not psk:
            print(f"skipped {ssid}: password not saved in the keyfile", file=sys.stderr)
            continue
        seen.add(ssid)
        out.append({"ssid": ssid, "key_mgmt": km, "psk": psk,
                    "hidden": cp.get("wifi", "hidden", fallback="false") == "true"})
    return out


def _write_keyfile(path: Path, cp: configparser.ConfigParser) -> None:
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".sysup-", suffix=".tmp")  # mode 600
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            cp.write(f, space_around_delimiters=False)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def _valid_wifi(e) -> bool:
    return (isinstance(e, dict) and isinstance(e.get("ssid"), str) and e["ssid"]
            and e.get("key_mgmt", "") in WIFI_KEY_MGMT and isinstance(e.get("psk", ""), str)
            and bool(e.get("key_mgmt")) == bool(e.get("psk")))


def wifi_write(d: Path, entries) -> list:
    """Add missing networks, update the password of existing ones. Returns 'added|updated|unchanged SSID' lines."""
    if not isinstance(entries, list):
        raise ConfigError("wifi list must be a JSON list")
    local = {}
    for path, cp, ssid in _wifi_files(d):
        local.setdefault(ssid, []).append((path, cp))
    out = []
    for e in entries:
        if not _valid_wifi(e):
            print(f"skipped invalid entry {e.get('ssid', '?') if isinstance(e, dict) else '?'}", file=sys.stderr)
            continue
        ssid, km, psk = e["ssid"], e.get("key_mgmt", ""), e.get("psk", "")
        if ssid in local:
            changed = False
            for path, cp in local[ssid]:
                cur = (cp.get("wifi-security", "key-mgmt", fallback=""),
                       _gk_unescape(cp.get("wifi-security", "psk", fallback="")))
                if cur == (km, psk):
                    continue
                if km:
                    if not cp.has_section("wifi-security"):
                        cp.add_section("wifi-security")
                    cp["wifi-security"]["key-mgmt"] = km
                    cp["wifi-security"]["psk"] = _gk_escape(psk)
                    cp.remove_option("wifi-security", "psk-flags")  # secret now lives in the file
                else:
                    cp.remove_section("wifi-security")
                _write_keyfile(path, cp)
                changed = True
            out.append(f"{'updated' if changed else 'unchanged'} {ssid}")
            continue
        cp = _keyfile()
        cp["connection"] = {"id": _gk_escape(ssid), "uuid": str(uuid.uuid4()), "type": "wifi"}
        cp["wifi"] = {"mode": "infrastructure", "ssid": _gk_escape(ssid)}
        if e.get("hidden") is True:
            cp["wifi"]["hidden"] = "true"
        if km:
            cp["wifi-security"] = {"key-mgmt": km, "psk": _gk_escape(psk)}
        cp["ipv4"] = {"method": "auto"}
        cp["ipv6"] = {"addr-gen-mode": "default", "method": "auto"}
        name = re.sub(r"[/\x00]", "_", ssid).lstrip(".") or "wifi"
        path = d / f"{name}.nmconnection"
        if path.exists():
            path = d / f"{name}-{cp['connection']['uuid'][:8]}.nmconnection"
        _write_keyfile(path, cp)
        local[ssid] = [(path, cp)]
        out.append(f"added {ssid}")
    return out


def main(argv) -> int:
    cmd, args = (argv[0], argv[1:]) if argv else ("", [])
    if cmd in ("plan", "choose", "status", "menu", "add", "once-done", "once-skip",
               "account", "repos", "select-repos"):
        msg = migrate_config()
        if msg:
            print(msg, file=sys.stderr)
    if (cmd == "plan" and len(args) == 1) or (cmd == "preview" and not args):
        repo = load_repo()
        cfg = effective(repo, persist=cmd == "plan")
        selection = cfg["select"]
        picks = (selection.get("dotfiles"), selection.get("repos"), selection.get("repos_seen"))
        if cmd == "plan":
            write_plan(repo, cfg, Path(args[0]), *picks)
        else:
            with tempfile.TemporaryDirectory(prefix="sysup-preview.") as directory:
                plan = Path(directory)
                write_plan(repo, cfg, plan, *picks)
                files = [repo.root / "packages.toml", repo.root / "profiles" / f"{cfg['profile']}.toml"]
                print(preview_text(plan, cfg["profile"], cfg["dotset"], features(repo, cfg),
                                   shutil.get_terminal_size((100, 24)).columns, usage_types(*files)))
        return 0
    if cmd == "unlisted" and len(args) == 1:
        print("\n".join(unlisted_rows(Path(args[0]))))
        return 0
    if cmd == "unused" and len(args) in (1, 2) and (len(args) == 1 or args[1].isdigit()):
        print("\n".join(report(Path(args[0]), int(args[1]) if len(args) == 2 else 60)))
        return 0
    if cmd == "add" and len(args) in (3, 4):
        cmd_add(*args)
        return 0
    if cmd == "choose" and len(args) in (1, 2):
        repo = load_repo()
        if args[0] not in repo.profiles:
            raise ConfigError(f"unknown profile '{args[0]}' — choose one of: {', '.join(repo.profiles)}")
        dotset = args[1] if len(args) == 2 else repo.profiles[args[0]].get("dotset", "none")
        if dotset != "none" and dotset not in repo.dotsets:
            raise ConfigError(f"unknown dotfile set '{dotset}' — choose one of: none, {', '.join(repo.dotsets)}")
        cfg = load_local()
        cfg["profile"], cfg["dotset"] = args[0], dotset
        save_local(cfg)
        print(f"profile: {args[0]}   dotset: {dotset}")
        return 0
    if cmd == "report-name" and len(args) == 1:
        cfg = load_local()
        if args[0]:
            cfg["report"]["name"] = args[0]
        else:
            cfg["report"].pop("name", None)
        save_local(cfg)
        print(f"reports: {args[0] or 'anonymous'}")
        return 0
    if cmd == "feature" and len(args) == 2:
        name, state = args
        if state not in ("on", "off") or not re.fullmatch(r"[a-z0-9-]+", name):
            raise ConfigError("usage: feature NAME on|off")
        cfg = load_local()
        cfg["features"] = [f for f in cfg["features"] if f != name] + ([name] if state == "on" else [])
        save_local(cfg)
        print(f"features: {' '.join(cfg['features']) or '(none)'}")
        return 0
    if cmd == "profiles" and not args:
        repo, cfg = load_repo(), load_local()
        default = cfg["profile"] if cfg["profile"] in repo.profiles else \
            host_profile(repo, os.environ.get("HOSTNAME") or socket.gethostname())
        for name, p in repo.profiles.items():
            print(f"{name}\t{p.get('description', '')}\t{'*' if name == default else ''}")
        return 0
    if cmd == "first-run" and args in ([], ["start"], ["done"]):
        cfg = load_local()
        if args:
            cfg["first_run"] = datetime.date.today() if args == ["done"] else "in-progress"
            save_local(cfg)
        # Stamped one-time actions = set up before first_run existed.
        old = any(isinstance(v, datetime.date) for v in cfg["once"].values())
        print("in-progress" if cfg["first_run"] == "in-progress" else
              "done" if cfg["first_run"] or old else "pending")
        return 0
    if cmd == "report-url" and not args:
        print(report_url(load_repo(), load_local()))
        return 0
    if cmd == "status" and not args:
        repo = load_repo()
        print("\n".join(status_lines(repo, effective(repo))))
        return 0
    if cmd == "actions" and args:
        print("\n".join(actions_table(args)))
        return 0
    if cmd == "menu" and args:
        repo = load_repo()
        print("\n".join(menu_rows(repo, effective(repo), args)))
        return 0
    if cmd == "account" and len(args) <= 1:
        cfg = load_local()
        if args:
            if not _ACCOUNT.fullmatch(args[0]):
                raise ConfigError(f"not a GitHub account name: '{args[0]}'")
            cfg["github"] = args[0]
            save_local(cfg)
        print(github_account(cfg))
        return 0
    if cmd == "repos" and not args:
        repo, cfg = load_repo(), load_local()
        acct = github_account(cfg)
        try:
            listing = gh_repos(acct) if acct else ConfigError("no account: gh not logged in, set one in Profile")
        except ConfigError as e:
            listing = e
        print("\n".join(repo_rows(repo, cfg, listing)))
        return 0
    if cmd == "select-repos":
        i = args.index("--seen") if "--seen" in args else None
        select_repos(load_repo(), args[:i], None if i is None else args[i + 1:])
        return 0
    if cmd in ("once-done", "once-skip") and args:
        ids = _once_ids(args)
        if cmd == "once-skip" and len(ids) != len(args):
            raise ConfigError(f"not a one-time action: {' '.join(set(args) - set(ids))}")
        if ids:
            cfg = load_local()
            for i in ids:
                cfg["once"][i] = "skip" if cmd == "once-skip" else datetime.date.today()
            save_local(cfg)
        return 0
    if cmd in ("wifi-read", "wifi-write") and len(args) <= 1:
        d = Path(args[0] if args else NM_DIR)
        if cmd == "wifi-read":
            print(json.dumps(wifi_read(d)))
        else:
            try:
                entries = json.load(sys.stdin)
            except json.JSONDecodeError:
                raise ConfigError("wifi list on stdin is not JSON") from None
            print("\n".join(wifi_write(d, entries)))
        return 0
    print(__doc__.split("Commands:")[1].rstrip(), file=sys.stderr)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except ConfigError as e:
        print(f"sysup: {e}", file=sys.stderr)
        sys.exit(2)
