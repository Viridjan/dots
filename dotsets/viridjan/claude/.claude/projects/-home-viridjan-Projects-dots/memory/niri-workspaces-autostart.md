---
name: niri-workspaces-autostart
description: 2026-12-06 workspace names shared (social, media, main, extra), order = config list order via niri-ws-order; login apps per profile in TOML [autostart]
metadata:
  type: feedback
---

User 2026-12-06: workspace names are shared by every machine unless the user says otherwise; their order on the monitor must be the declaration order in config.kdl (`niri-ws-order`, run at login only — user's choice). Which apps open at login is per machine, set in sysup TOML: `[autostart] apps` in packages.toml + profiles/<name>.toml + local config `[autostart]` add/remove (user picked this over a menu pick). Renamed the same day: games → main (3), main → extra (4); games and the login Brave open on main.

**Why:** one shared layout, machine differences only where needed (see [[feedback-shared-vs-per-device]]).

**How to apply:** new login app → the right `[autostart]` list, never a hand-written kdl; new or renamed workspace → config.kdl `workspace` lines (order matters), then rename live with `set-workspace-name` + `niri-ws-order` (a reload after a rename shuffles them). See [[niri-gaming]].
