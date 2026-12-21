# sstack

A Claude Code plugin of skills and agents that set how a coding agent works: short, detailed replies, deliberate use of subagents, simple code, and proof that each change works.

## What's included

- **`/sstack:coder-mode`**: the entry point. It sets the working style and hands off to another skill when that skill's trigger fires.
- **`/sstack:coder-help`**: answers questions about sstack and picks the skill, playbook, or principle for a task.
- **Workflow skills**: `how`, `why`, `architect`, `arena`, `swarm`, `interrogate`, `reflect`, `figure-it-out`, `tdd`, `recall`, `teach`, `ketchup`, `correct`, `sharpen`, `in-your-own-words`, `show-me-your-work`, `blast-radius`, `benchmark-checklist`, and others.
- **Verification skills**: `create-verification-skill` and `maintain-verification-skill` give agents a scripted way to drive your app. `create-formal-verification-skill`, `maintain-formal-verification-skill`, and `statechart` check properties that tests rarely reach, such as races and state machines.
- **Writing skills**: `unslop`, `technical-writing`, and `no-comments`.
- **Automation skills**: `make-bot-ui` builds a page whose buttons start a cloud scheduled task. `setup-issue-bot` installs the issue bot, two cloud scheduled tasks that triage Slack bug reports and reproduce them into draft pull requests. [`docs/automations.md`](docs/automations.md) walks through both and covers how to define your auto mode.
- **24 `principle-*` skills**: one engineering principle each. `coder-mode` cites them when they shape a decision.
- **Two agents**: `sstack:coder-agent`, which runs a whole session in coder-mode's style (`claude --agent sstack:coder-agent`) or serves as the delegate coder-mode spawns for code-writing and helper tasks, and `sstack:comment-sicko`, which reviews code comments.

Skills live in [`skills/`](skills/), agents in [`agents/`](agents/), and the plugin manifest in [`.claude-plugin/`](.claude-plugin/). [`automations/`](automations/) holds packs that setup skills copy into your repository. They aren't plugin skills.

## Install

In Claude Code:

```
/plugin marketplace add shishirmehto/sstack
/plugin install sstack@sstack
```

Or from a shell:

```bash
claude plugin install sstack --marketplace shishirmehto/sstack
```

Restart Claude Code, then:

1. Run `/sstack:setup-sstack` in a project to choose a model per role. This writes `.claude/sstack-models.md` in that project.
2. Run `/sstack:coder-mode` to start working in the style.

Plugin skills are namespaced, so every skill is `/sstack:<name>` and every agent is `sstack:<name>`. The short form, such as `/coder-mode`, also works when no other installed skill has that name.

## Updates

The plugin has no `version` field, so each commit on `main` is a new version. To update by hand:

```bash
claude plugin update sstack@sstack
```

To update on startup instead, open `/plugin`, go to **Marketplaces**, select `sstack`, and choose **Enable auto-update**. Third-party marketplaces have auto-update off by default.

## Upgrade from coder-stack

sstack was called coder-stack. The GitHub repository moved with it, and GitHub redirects the old address. If you installed the plugin under the old name, swap the marketplace and reinstall:

```bash
claude plugin marketplace remove coder-stack
claude plugin marketplace add shishirmehto/sstack
claude plugin install sstack@sstack
```

If you installed from a clone, pull `main` and use its path in the second command. Restart Claude Code, then run `/sstack:setup-sstack` in each project that has a `.claude/coder-stack-models.md`. It carries your model choices over to `.claude/sstack-models.md`. Until you run it, that project uses the default models.

## Develop

Install from your clone instead of GitHub. A local directory marketplace loads in place, so your edits apply to every project without a push:

```bash
claude plugin marketplace add ~/git/sstack
```

```bash
claude plugin install sstack@sstack
```

Edits take effect at the next session start, or run `/reload-plugins` in a running session. Both marketplaces are named `sstack`, so add either your clone or the GitHub repo, not both.

To try a branch for one session without installing it:

```bash
claude --plugin-dir ~/git/sstack
```

Before you push, check the manifests and run the script tests:

```bash
claude plugin validate .
```

```bash
cd skills/coder-mode/scripts && bun test watch-pr check-plan
```

The issue bot's Slack guard hook has its own tests:

```bash
node --test automations/issue-bot/hooks/guard-slack-thread.test.mjs
```

`statechart` has its own tests. The tests that run TLC skip unless `TLA2TOOLS` is set:

```bash
cd skills/statechart/scripts && npm install && npm test
```

`claude plugin validate --strict` fails on the missing `version`. That is expected, so leave out `--strict`.

## Requirements

- [Claude Code](https://claude.com/claude-code)
- [Bun](https://bun.sh), for the helper scripts in `skills/coder-mode/scripts`. The scripts install their own `node_modules/` on first run.
- For `/statechart` only: Node 22.18 or later (or Bun or Deno), and [mise](https://mise.jdx.dev), which installs TLC and Java on the first run. Without mise, set `TLA2TOOLS` to a `tla2tools.jar` and `JAVA` to a Java 11 or later binary.

## Port notes

[`docs/port-notes.md`](docs/port-notes.md) lists what changed from upstream and what was left out.

## Roadmap

Plugin packages for Codex and Cursor are planned. They can point at the same `skills/` and `agents/` folders.
