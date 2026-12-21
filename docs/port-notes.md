# coder-stack port notes

This file records how adapted skills differ from their sources, called upstream below. [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md) lists the sources and their licenses.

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
- Upstream `bf0c7cd` and `2f87c85` cut most skills to much shorter texts and removed the subagents from `how`, `why`, `reflect`, and `architect`. coder-stack keeps its longer skills, which carry its own session lessons. It takes the shorter Babysit, Multi-phase plan, and Opening a PR playbooks, and drops the plan checker script that only the longer plan used.
- The Orchestrate playbook stays, although upstream `2f87c85` deleted it. So do the playbook steps that run `how`, because `how` still uses subagents here, and the lessons added to Feature, Perf issue, Shipping, Autopilot-full, and Authoring a skill.
- Upstream's default models are not used. `/setup-coder-stack` owns the defaults here.

## Skills from Lauren Tan's other repositories

Reviewed [noodle](https://github.com/poteto/noodle) at `82d2921` (2026-03-19) and [brainmaxxing](https://github.com/poteto/brainmaxxing) at `ec4d8e4` (2026-02-27).

- Ported from noodle: `ruminate`, which now writes to skills, rules, and memory instead of a `brain/` folder, and `go-best-practices`.
- Already covered here: `review` and `adversarial-review` (`interrogate`), `plan` and `execute` (the `coder-mode` playbooks), `debugging` (the bug fix playbook), `testing` (`tdd`), `ts-best-practices`, `reflect`, `unslop`.
- Tied to noodle or to a `brain/` folder: `brain`, `meditate`, `todo`, `refine`, `schedule`, `quality`, `oops`, `noodle`, `worktree`.
- Not reviewed for origin and license, or adapted from other authors: `react-best-practices` (from Vercel), `frontend-design`, `skill-creator`, `interaction-design`, `make-interfaces-feel-better`, `ast-grep`, `find-skills`. Get these from their own authors.
- Skipped as project conventions: `commit`, `codex`.

## Bring in upstream changes

Last reviewed upstream commit: `aa9d1df` (2026-12-03).

Use `cursor/plugins`. `poteto/plugins` is an older fork whose main branch stops at `74dd229` (2026-06-06).

1. In a clone of `cursor/plugins`, list what is new: `git log --oneline aa9d1df..origin/main -- pstack`. Swap in the commit recorded above.
2. Sort each commit into port, adapt, or skip. A bug fix or a new skill usually ports. A change to text that coder-stack has edited needs a merge by hand, so that its own lessons survive.
3. Apply the name changes in the table above to everything you port.
4. Add each new skill to `coder-help`, its recipes, and the README.
5. Record each skip and its reason under **Not ported**, update the commit recorded above, and run the checks in the README.

## Scripts

- `skills/coder-mode/scripts` needs `bun`. It installs its own `node_modules/` on first run, which is gitignored.
