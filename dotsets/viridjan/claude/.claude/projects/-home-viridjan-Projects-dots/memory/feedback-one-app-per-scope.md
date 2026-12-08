---
name: feedback-one-app-per-scope
description: user wants only one installed app per scope (CAD, mail, music, browser…); check overlap before adding an app
metadata:
  type: feedback
---

User wants one app per scope (2026-12-08). Kept: SolidCraft (3D CAD), Spotify app, Brave + Tor, Nautilus, MailCraft, VLC (video), sysup (no package/update GUIs), Dolphin flatpak (emulation), Steam (games, no Bottles/Battle.net/EmuDeck/PrimeHack). Removed via `[paru].remove`/`[flatpak].remove`.

**Why:** duplicate apps clutter the launcher and multiply shortcuts (the P/O shortcut hunt).
**How to apply:** before adding a package, check what already covers its scope and ask which one stays. Different scopes are fine (2D CADCraft vs 3D SolidCraft, viewer vs editor). Dux Player needs mpv as its audio backend: removing mpv cuts its formats. Related: [[dots-package-preferences]], [[feedback-lowest-maintenance]].
