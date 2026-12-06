# Claude Code

How Claude Code is set up on these machines.

## Claude Code

The Claude setup action checks user-scope plugins before installing them.
Graphify is managed as a Claude skill: the `graphifyy` CLI comes from the uv
package list, and setup runs `graphify install --platform claude` only when
the Graphify skill is missing. Installation failures retain their error output.

**RAG tools** (desktop, `rag-stack` feature; details in `docs/rag-tools.md`):
the same action starts Milvus (`rag/docker-compose.yml`, 127.0.0.1:19530, data in
`/mnt/data/milvus`) and registers the `claude-context` and `godot` MCP servers for
Claude Code and Codex. The ollama action pulls `nomic-embed-text`; LightRAG runs one
server per document set from the template `lightrag@.service`: `lightrag@summit`
(127.0.0.1:9621) and `lightrag@dots` (127.0.0.1:9622), settings in
`~/.local/share/lightrag/<set>/.env`. It uses the capped `qwen3.5`, so set
`EMBEDDING_TIMEOUT=600`. Index a project's docs with `lightrag-index <project-dir>` (starts the set's server, syncs, waits, stops; `--dry-run`, `--keep-running`). The dots docs re-index daily by themselves (`lightrag-index@dots.timer`; log: `journalctl --user -u lightrag-index@dots`).
First index per repo, by hand: ask the agent to `index_codebase` the repo (Claude
Context); for LightRAG upload docs at http://127.0.0.1:9621 or drop them in
`~/.local/share/lightrag/summit/inputs/` and scan.

Always open Claude Code from `~/Projects`, not from `~/Projects/dots`:

```bash
cd ~/Projects && claude
```

Memory and project context are scoped to the working directory at launch.
Opening from `~/Projects/dots` creates a separate scope — prior conversation context
and memory won't load.

When working on dots inside a Claude session, just `cd ~/Projects/dots` from within it.

### Launching Claude

The fish `claude` function launches the Claude Code binary directly and passes
all arguments through. The former `claude-auto-retry` wrapper built a POSIX shell
command for tmux that fish rejected (`rc=$?`), causing an immediate `[exited]`.
Existing fish sessions can reload the fix with:

```fish
source ~/Projects/dots/dotsets/viridjan/fish/.config/fish/functions/claude.fish
```

For a one-off direct launch, use `command claude` in fish.

### Statusline

The statusline is assembled by `~/.claude/statusline.sh`, which runs each segment
script (caveman, ponytail, model, topic + directory) and glues the output together.
`[TOPIC: …]` uses the latest nonempty manual `/rename` title, falling back to
an automatic title only when no manual title exists. Transcript JSON spacing
is irrelevant; incomplete or malformed lines are skipped.
`[DIR: …]` abbreviates the home directory and its descendants with `~`, while
similarly named sibling directories retain their full paths. Both tags need `jq`. Plugin paths are
resolved at runtime, so a plugin update never requires touching `settings.json`.

To add a segment, add one line to `statusline.sh` — nothing else needs changing.
