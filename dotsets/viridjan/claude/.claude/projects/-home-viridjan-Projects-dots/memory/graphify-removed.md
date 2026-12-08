---
name: graphify-removed
description: 2026-12-06 tracked graphify-out/ deleted from dots (314 commits stale); regenerate on demand only
metadata:
  type: project
---

User decided 2026-12-06: `graphify-out/` and `.graphifyignore` deleted from the dots repo. The graph was last refreshed 2026-10-27 and 314 commits stale; the graphify skill treats an existing graph as the first source, so a stale one misleads.

**Why:** unused graph = misleading answers + upkeep; CLAUDE.md, memory and LightRAG (`lightrag@dots`) cover the repo.

**How to apply:** don't re-add a tracked graph. The graphify skill stays installed; run `/graphify` only when asked, its output is gitignored (2026-12-08; local graphify-out/ deleted). See [[lightrag-instances]], [[feedback-lowest-maintenance]].
