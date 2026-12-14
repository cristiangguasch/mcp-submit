---
name: mcp-submit
description: Submit an MCP server to every directory, registry, awesome list, marketplace and hub that lists MCP servers (64 catalogues - Official MCP Registry, Glama, awesome-mcp-servers, mcp.so, MCPServers.org, Docker MCP Catalog, Cline, Claude Connectors Directory, ChatGPT, Grok Bot, Microsoft Copilot and more), and track each listing. Use when the user wants to list, publish, submit, distribute or promote an MCP server, get it into MCP directories or the Claude/ChatGPT connector directories, or check the status of earlier submissions.
---

# MCP Submit

Lists the user's MCP server everywhere it fits: builds one listing kit, filters 64 catalogues to the ones the server qualifies for, submits in the right order, prepares packs for the portals only the user can submit to, and keeps a ledger.

Files in this skill:
- `references/directories.json` - all 64 catalogues: URLs, method, eligibility, requirements, prerequisites
- `references/playbooks.md` - how to submit for each method, and the approval rules
- `references/claude-directory.md` - Claude Connectors/Plugin Directory specifics
- `references/kit-template.json` - the listing kit schema
- `references/links.md` - every link, grouped
- `scripts/plan.py` - eligibility filter, phased plan, ledger

Work in the user's MCP server repository. State lives in `<repo>/.mcp-submit/` (`kit.json`, `ledger.json`, portal packs). Suggest adding it to `.gitignore` if it should stay private.

## Hard rules

- Every public action (PR, issue, form submit, registry publish, email, repo topic change) needs the user's yes in chat after they see the exact content. A batch approval must name each item.
- Never create accounts, pay, solve captchas, accept terms, or do identity/business verification. Hand those to the user.
- Never type or store passwords, API keys or reviewer credentials.
- Re-read each site's live submission page or CONTRIBUTING before submitting; `directories.json` was last checked 2026-12-14 and sites change.
- One submission per catalogue. Check for an existing listing or open PR first.

## Workflow

### 1. Build the kit
Read the repo (README, package.json / pyproject, server code for tool names and annotations, LICENSE, existing server.json, .well-known files, git remote). Fill `.mcp-submit/kit.json` from `references/kit-template.json`. Then ask the user, in one message, only for what is still missing. Typical gaps: remote URL, auth method, logo, privacy/terms URLs, support email, categories, whether a reviewer account exists, paid Claude plan, paid directories wanted.

Write copy once, reuse everywhere: one-liner <=100 chars (Registry limit), a 120-char and 200-char variant, long description built around jobs in the buyer's words. Name the task phrase users would type ("track invoices"), not internal jargon.

### 2. Readiness check
Report pass/fail for: hosted over https with Streamable HTTP (remote marketplaces need it); OAuth for user data (Claude, ChatGPT, Microsoft); every tool has a title and read-only/destructive annotation; public repo and licence (lists need a repo; Cursor, Grok, Docker need a permissive licence); package published with registry name (local servers); privacy, terms, support contact; reviewer account. Failing items do not block open catalogues, only the marketplaces that need them. Offer fixes you can make in the repo (annotations, server.json, gemini-extension.json, plugin manifests, README install section).

### 3. Plan
```bash
python3 <skill>/scripts/plan.py --kit .mcp-submit/kit.json --ledger .mcp-submit/ledger.json
```
Each line shows `monthly_traffic` (estimated monthly visits) and `domain_rating` (host site authority; GitHub lists inherit GitHub's), and each phase is ordered by traffic after prerequisites. Use them to prioritise and to tell the user where a listing is worth the effort. Add `--include-paid` only if the user wants paid listings. Show the user the phased plan and the skipped list with reasons. Items marked RECHECK need something first (a plugin package, OAuth, a working form): offer it.

Order:
1. Official MCP Registry (several catalogues import it), then Glama (punkpeye lists need it).
2. Community directories and GitHub lists, same day - list queues are long.
3. Developer-tool catalogues (Docker, Cline, Kilo, Gemini CLI, Raycast, ToolHive, Grok Build, Cursor) if developers use the product.
4. Reviewed AI marketplaces (Claude, ChatGPT, Grok Bot, Microsoft, ...) together in one week once readiness passes. The user submits; you produce portal packs.
5. Partner programmes and email routes: drafts only.

### 4. Submit
Follow `references/playbooks.md` for each item's `method`. Get approval per batch (for example: "these 6 PRs", each listed with repo and title), then act. Update the ledger after every item: `state` = `submitted` | `in_review` | `needs_user` | `live` | `rejected` | `skipped_by_user`, plus `submitted_on`, `submission_link`, `listing_url`.

### 5. Report
```bash
python3 <skill>/scripts/plan.py --status --ledger .mcp-submit/ledger.json
```
End with three lists: **Submitted** (with links), **Waiting on review**, **Needs you** (each with the exact next step and URL). Mention follow-ups: claim the Glama listing, check PRs in a few days, publish the Claude listing after approval, push customers to connect (Claude ranks by usage).

## Status check mode
When asked "how are my submissions doing": load the ledger, check each open PR/issue with `gh pr view` / `gh issue view`, search each directory for the server name, mark live ones with their URL, answer any maintainer comments (drafts for approval), and print the status report.

## Updating the directory list
To refresh `references/directories.json`, open each entry's `submission_url` and update `status`, `requirements` and `pricing` where they changed. To add a catalogue, give it the same fields (group, phase, method, server_types, needs_public_repo, status, actor, prerequisites).
