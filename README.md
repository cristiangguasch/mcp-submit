# Submit your MCP server to 64 directories & repos (mcp-submit)

A Claude Code skill that lists your MCP server everywhere MCP servers get listed: the Official MCP Registry, Glama, the awesome lists, community directories, developer-tool catalogues (Docker, Cline, Kilo, Gemini CLI, Raycast...), and the AI assistant marketplaces (Claude, ChatGPT, Grok, Microsoft Copilot...). 64 catalogues in total.

It reads your server's repository, builds one listing kit, works out which catalogues your server qualifies for, submits in the right order, prepares ready-to-paste packs for the portals only you can submit to, and keeps a ledger of every submission.

## Install

As a plugin, from Claude Code:

```
/plugin marketplace add cristiangguasch/mcp-submit
/plugin install mcp-submit@mcp-submit
```

Or as a plain skill:

```bash
git clone https://github.com/cristiangguasch/mcp-submit.git
ln -s "$PWD/mcp-submit/skills/mcp-submit" ~/.claude/skills/mcp-submit
```

## Use

Open Claude Code in your MCP server's repository and ask:

> Submit this MCP server to all the MCP directories.

Later:

> How are my MCP directory submissions doing?

What happens:

1. **Kit** - reads the repo (README, package files, tool definitions, licence) and asks only for what's missing: remote URL, auth, logo, privacy/terms URLs, support email.
2. **Readiness** - checks hosting, OAuth, tool annotations, licence, public repo, and offers fixes (annotations, `server.json`, plugin manifests).
3. **Plan** - filters the 64 catalogues by server type, repo, status and price, orders them in five phases, and ranks each phase by monthly traffic and domain rating.
4. **Submit** - publishes to the Official MCP Registry, opens PRs and issues with `gh`, fills web forms in the browser, and writes portal packs for Claude, ChatGPT, Microsoft and others.
5. **Report** - submitted, waiting on review, needs you.

You stay in control: every PR, issue, form, registry publish and email is shown to you and needs your OK. Account creation, payments, captchas, identity verification, legal terms and credentials are always left to you.

State is kept in `.mcp-submit/` in your server repo (`kit.json`, `ledger.json`, portal packs).

## What's inside

```
skills/mcp-submit/
  SKILL.md                         workflow and rules
  references/directories.json      64 catalogues: URLs, traffic, domain rating, method, eligibility, requirements
  references/links.md              every link, grouped
  references/playbooks.md          how to submit per method
  references/claude-directory.md   Claude Connectors / Plugin Directory notes
  references/kit-template.json     listing kit schema
  scripts/plan.py                  eligibility filter, phased plan, ledger
```

Run the planner on its own:

```bash
python3 skills/mcp-submit/scripts/plan.py --kit .mcp-submit/kit.json --ledger .mcp-submit/ledger.json
python3 skills/mcp-submit/scripts/plan.py --status --ledger .mcp-submit/ledger.json
```

## Keeping it current

Directory rules change often. The skill re-reads each site's live submission page before submitting. Directory data was last checked 2026-12-14; corrections and new catalogues are welcome as PRs to `references/directories.json`.

## License

MIT
