# coder-stack port notes

Upstream is [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan.

Ships as the `coder-stack` Claude Code plugin, with skills in `skills/` and agents in `agents/`. Entry point is `/coder-stack:coder-mode`.

## What changed from upstream

| Upstream (Cursor) | Here (Claude Code) |
|---|---|
| upstream mode skill and agent, `Comment Sicko` | `/coder-mode`, `coder-agent`, `comment-sicko` |
| `Task` tool, `generalPurpose`, `AskQuestion` | `Agent` tool, `general-purpose`, `AskUserQuestion` |
| `readonly: true` subagents | `general-purpose` with a no-edit prompt |
| cloud agents (`environment: "cloud"`) | background agents with `isolation: "worktree"` |
| Cursor models rule in `~/.cursor/rules/` + reasoning budget | `.claude/coder-stack-models.md`, with an optional effort per role and no budget |
| models: opus / gpt-sol / grok | `opus` / `fable` / `sonnet` |
| `~/.cursor/projects/<slug>/agent-transcripts/` | `~/.claude/projects/<slug>/<session-id>.jsonl` |
| `cursor-team-kit` `deslop`, `control-ui`, `control-cli` | built-in `/simplify`, browser tools, `/run` |
| Cursor built-in `create-skill` | `skill-creator` when installed |
| Cursor `/loop` | Claude Code `/loop` |

Also changed:

- `coder-mode` Autonomy defers to this repo's `CLAUDE.md`.
- Shipping warns off `gh pr merge --auto`.

## Not ported

- `docs/guide` is dropped. It is a Cursor walkthrough.
- The multi-vendor review panels are Claude-only now. `arena`, `interrogate`, and `architect` compare Claude models against each other.
- `/statechart` has no Lean 4 proof support (upstream `4d5593e`).
- Upstream `bf0c7cd` and `2f87c85` cut most skills to much shorter texts, removed the subagents from `how`, `why`, `reflect`, and `architect`, and dropped the Orchestrate playbook. coder-stack keeps the longer versions, which carry its own session lessons.
- Upstream's default models are not used. `/setup-coder-stack` owns the defaults here.

## Bring in upstream changes

Last reviewed upstream commit: `aa9d1df` (2026-12-03).

1. In a clone of `cursor/plugins`, list what is new: `git log --oneline aa9d1df..origin/main -- pstack`. Swap in the commit recorded above.
2. Sort each commit into port, adapt, or skip. A bug fix or a new skill usually ports. A change to text that coder-stack has edited needs a merge by hand, so that its own lessons survive.
3. Apply the name changes in the table above to everything you port.
4. Add each new skill to `coder-help`, its recipes, and the README.
5. Record each skip and its reason under **Not ported**, update the commit recorded above, and run the checks in the README.

## Scripts

- `skills/coder-mode/scripts` needs `bun`. It installs its own `node_modules/` on first run, which is gitignored.
