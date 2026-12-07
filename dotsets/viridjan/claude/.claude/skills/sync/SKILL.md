---
name: sync
description: Use when ending a session in any git project — refreshes CLAUDE.md and README, saves session memories, commits all changes, and pushes to remote. Trigger: /sync
trigger: /sync
---

# /sync — End-of-session sync for the current project

Wraps up a working session in the project it is launched in.

## 0. Find the project
The project is the git repo of the current working directory:

```bash
ROOT=$(git rev-parse --show-toplevel)
```

If the cwd is not inside a repo (e.g. Claude was opened in `~/Projects`), use the repo this
session worked in (the one holding the files edited this session). If that is more than one
repo, or none can be told apart, ask which one. Every step below runs in `$ROOT`.

## Steps

### 1. Refresh CLAUDE.md
Update `$ROOT/CLAUDE.md` for what changed this session (new commands, rules, behaviour,
layout). Edit only the affected parts; if the project has no CLAUDE.md, invoke the `init`
skill. Skip silently when nothing it documents changed.

### 2. Update README.md
If `$ROOT/README.md` exists, update it when user-visible behaviour changed this session
(install steps, commands, packages, manual steps, setup). Remove stale entries. The README
(and any human docs it points to, e.g. `docs/`) is human-facing: update only what changed.
Skip if no user-visible changes were made.

### 3. Save memories
Review the conversation and save anything worth keeping across sessions:
- User preferences or feedback given this session
- Project state changes (new rules, workflows, decisions)
- Anything that would change how you'd approach this project next time

Use the memory types `user`, `feedback`, `project`, `reference`, in the memory directory of
this session. Skip ephemeral task details. If that directory is a link into a git repo (e.g.
the dots repo's `claude` stow package), write the file there and follow that repo's rules
(dots: `stow --restow -t ~ claude` afterwards).

### 4. Commit
```bash
cd "$ROOT"
git add -A          # review first: never stage secrets or files .gitignore should cover
git status --short  # confirm what's staged
git commit -m "$(cat <<'EOF'
<type>(<scope>): <summary of session changes>

<Co-Authored-By line from the current attribution instructions>
EOF
)"
```
Conventional commits format. Respect the repo's hooks (no `--no-verify`).

### 5. Push
```bash
git push            # current branch to its upstream
```
No upstream → `git push -u origin "$(git branch --show-current)"`. On the default branch
of a repo that works through pull requests, ask before pushing.

## Notes
- If nothing changed (`git status` clean) and nothing is unpushed, skip commit/push and say so
- If the memory lives in another repo (dots), commit and push that repo too
- Confirm the push succeeded (`git status -sb` shows no `ahead`) before reporting done
