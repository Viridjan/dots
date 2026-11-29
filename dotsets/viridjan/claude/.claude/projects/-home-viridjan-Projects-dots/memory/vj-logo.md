---
name: vj-logo
description: fastfetch Vj logo (fish vj-logo.txt) = user's pasted figlet Slant Relief "Vj", verbatim; don't redraw
metadata:
  type: feedback
---

`dotsets/viridjan/fish/.config/fish/vj-logo.txt` (first line starts `$1` = fastfetch colour 1, cyan) is "Vj" in the figlet font Slant Relief, as the user pasted it (2026-11-29), then trimmed at their request ("remove first and last column"): each row's first and last art character dropped (the edge `_`), slant indent and `$1` kept. Then "remove the underscores": every `_` → space (shape kept), trailing spaces cut; only `/\` strokes left. It replaced the flipped-Arch-logo V.

**Why:** user asked for the Slant Relief V reshaped like an upside-down Arch logo; my hand-redrawn version (thick tapering arms, flared tips) was "very bad", they said to use the paste as is. Earlier, a hand-redrawn Arch V was also rejected as "disfigured".

**How to apply:** never hand-redraw logo glyphs; use the user's text or a figlet/fastfetch output verbatim. Changing the look → offer existing figlet fonts, not custom ASCII.
