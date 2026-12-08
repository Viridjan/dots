---
name: dms-island-battery
description: DMS bar widgets are not per-machine; Surface-only battery done via the island status spot (hidden without a battery); island "lens" = media group
metadata:
  type: project
---

2026-12-08: user wanted the "lens" removed from the right-hand DMS bar and a battery shown only on the Surface.
- The lens is the island's **media** group: it shows a `search` icon when nothing plays. Turned off in
  `barConfigs[0].islandHomeLayout` (the media visualizer went with it).
- DMS bar widgets have no per-screen/per-machine filter and the bar `battery` widget renders even without a
  battery. Chosen (user): `islandHomeStatusContent = "battery"` — the island status shows the battery only
  where `BatteryService.batteryAvailable`, icon-only elsewhere. settings.json stays shared.

**Why:** one shared settings.json; a second bar for eDP-1 would drift.
**How to apply:** for per-machine DMS UI, look for a setting that hides itself by hardware before duplicating
bar configs. Edit settings.json with dms.service stopped. DMS QML is embedded in `/usr/bin/dms`
(`strings` it to read widget code). See [[feedback-shared-vs-per-device]], [[feedback-no-screenshots]].
