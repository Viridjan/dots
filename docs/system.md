# System: AI, snapshots, tuning

Local AI, Btrfs snapshots and the CachyOS optimisations sysup applies.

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


## System optimisations (CachyOS / Arch)

Most of these are automated — run `sysup --actions optimize`. It applies steps 1–5 below idempotently: CPU governor,
disabling NetworkManager-wait-online, masking lvm2-monitor, the rate-mirrors 2h
delay, the AMD GPU performance udev rule, and pacman's `VerbosePkgLists` (install and
upgrade lists as a table, one package per row; paru follows it too). It also comments out CachyOS's `DisableDownloadTimeout`, so a stalled download aborts instead of hanging forever (both also re-checked before every upgrade). Step 7 (EFI cleanup) stays manual
(EFI needs review); step 8 (autologin) is a DMS setting.

**No boot splash (2026-12-07).** The optimize action removes `splash` from the kernel
command line (`/etc/default/limine` `KERNEL_CMDLINE`, or `/etc/default/grub` on GRUB machines) and
rebuilds the boot config, so startup shows text instead of the Plymouth screen with three dots
that sat there 10-30 s before the login screen. If `limine-update` reports a conflicting config
(an old `/boot/EFI/limine/limine.conf`, which Limine reads instead of `/boot/limine.conf` when the
firmware starts it from that folder), sysup moves it to `limine.conf.sysup-old` and reruns the update.

**LTS kernel (2026-12-05).** Profiles with feature `lts-kernel` (desktop, plancia) list
`linux-cachyos-lts` and mainline `linux-cachyos` (+ headers); the optimize action moves `*lts`
to the front of `BOOT_ORDER` in `/etc/default/limine` and runs `limine-update`, so LTS boots
by default and mainline stays the next entry (rollback: pick it in the boot menu). On Plancia
the NVIDIA module must exist for both kernels (`sudo chwd -a -f`). The Surface boots GRUB:
`vjsurface` installs and boots `linux-surface-lts` when the linux-surface repo ships it,
otherwise `linux-surface` (generic LTS kernels lack the touch/pen patches). Output mode/VRR is set in `dotsets/viridjan/vj_desktop/.config/niri/cfg/display.kdl`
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

### 8. Graphical login

Every `sysup --actions services` run (part of the first run) checks that the machine boots to the
greeter, not a text console: greetd is the display manager (it takes over from SDDM or any other),
the default target is `graphical.target`, and greetd runs the DMS greeter instead of its text login.
The greeter offers every installed session: niri (always installed) and Plasma with `sysup --feature kde on`.
Changes apply at the next boot.

### 9. No autologin

Autologin stays off (`greeterAutoLogin` false in the shared DMS settings.json). The password typed at
the greeter unlocks the login keyring through `pam_gnome_keyring` (`sysup --actions keyring-pam`), so
no keyring prompt follows. With autologin the keyring stays locked and asks at every login; a blank
keyring password stores secrets unencrypted and gnome-keyring 51.1 then corrupts the file on multi-line
secrets (it fails to load at the next start). Toggling autologin in DMS moves a user-owned file over
`/etc/greetd/config.toml`; `sysup --actions optimize` puts it back to root:root 0644.
