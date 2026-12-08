---
name: feedback-minimal-niri-shortcuts
description: user wants few niri binds — no app-launch binds except Mod+Return terminal; shortcut-overlay shows binds grouped by action type
metadata:
  type: feedback
---

2026-12-08 the user cut niri binds 143 → 86: no H/J/K/L or U/I duplicates, no multi-monitor binds, no rare extras, and **no app-launch binds** (⌘⌥B/S/D/W/T/M gone; only ⌘⏎ terminal; nirius uninstalled). DMS panel binds (clipboard, notifications, power menu…) and ⌘Space launcher stay.

Shortcut overlay (⌘⌥K, `shortcut-overlay`): click-through top-right panel; tabs = focused app + niri only (user rejected a Terminal tab); one shortcut per row; the overlay's own keys hidden; niri rows grouped by action type (Spotify, Volume, Workspaces…), Craft apps by command-id prefix.

**Why:** user wants a small, readable set of shortcuts.
**How to apply:** don't add app-launch or duplicate binds; check `shortcuts KEY` before any new bind; new overlay content follows the rules above. Related: [[feedback-one-app-per-scope]], [[niri-gaming]].
