# Submission playbooks by method

Each directory in `directories.json` has a `method`. Use the matching playbook. Always open the live `submission_url` (or CONTRIBUTING file) first: the stored `requirements` may be out of date.

## Approval rules (apply to every playbook)

- **Public actions need a yes in chat.** Opening a PR or issue, submitting a web form, publishing to a registry and sending an email all publish something under the user's name. Show the exact content first. One approval may cover a batch only if the batch was listed item by item.
- **Accounts, payments, captchas:** never create an account, pay, or solve a captcha. Ask the user to do it, then continue.
- **Credentials:** never type passwords, API keys or reviewer credentials into a form or file. Reviewer test-account details go in by the user.
- **Legal and identity:** publisher terms, compliance acknowledgements, business verification, and the final Submit on reviewed marketplaces are the user's.
- After each action, update the ledger (`state`, `submitted_on`, `submission_link`).

## registry_cli - Official MCP Registry

1. Check `mcp-publisher` is installed (`mcp-publisher --help`); if not, show the install command from https://github.com/modelcontextprotocol/registry and ask before installing.
2. Run `mcp-publisher init` in the server repo to generate `server.json`; fill name (`registry_name`), description (<=100 chars), version, repository, and `remotes` (remote) or `packages` (local).
3. Local packages must carry the registry name: npm `package.json` `"mcpName"`, PyPI README comment `mcp-name: <name>`, Docker label `io.modelcontextprotocol.server.name`.
4. Namespace proof: `io.github.<user>/...` uses `mcp-publisher login github` (device flow: the user approves in the browser). A company domain uses `mcp-publisher login dns --domain <d>` or `login http`, which need a TXT record or `/.well-known/mcp-registry-auth` file the user adds. Hand the login step to the user.
5. With approval, `mcp-publisher publish`. Verify: `curl "https://registry.modelcontextprotocol.io/v0/servers?search=<name>"`.
6. Every later change (even the description) is a new version: bump `version` and publish again.

## auto_index - Glama, Gemini CLI

- **Glama:** after the registry entry, search https://glama.ai/mcp/servers for the server. If missing, the user can use Add Server (needs login). To claim, commit `/.well-known/glama.json` (`{"$schema":"https://glama.ai/mcp/schemas/server.json","maintainers":["<github-user>"]}`) to the repo or domain. punkpeye's lists need the Glama score badge, and the local list needs a Dockerfile configured on Glama.
- **Gemini CLI:** add `gemini-extension.json` at the repo root (name, version, `mcpServers`), then add the repo topic `gemini-cli-extension` (`gh repo edit --add-topic gemini-cli-extension`, with approval). The daily crawler lists it.

## github_pr - awesome lists, Docker, Kilo, ToolSDK, mcpHQ, TensorBlock, Raycast, Grok Build

1. `gh repo view <owner/repo>`; read CONTRIBUTING.md, the PR template, and 3-5 recently merged PRs to copy the exact format.
2. Check for an existing entry (`gh search code`, or grep the README) and for an open PR from this user; skip duplicates.
3. Fork, branch `add-<slug>`, make the one change the list asks for (correct category, alphabetical position, no other edits). Run any repo scripts it requires (Kilo: generate/test/typecheck; Docker: its wizard; Grok Build: regenerate index).
4. Show the diff, PR title and body. On approval: `gh repo fork --clone`, commit, push, `gh pr create`. Record the PR URL.
5. Title conventions: Awesome MCP List `Add owner/repo to <Category>`; Best-of `Add project: <name>`; punkpeye lists accept agent-written PRs fast-tracked when the title ends with three robot emoji (only if the user agrees the PR is agent-written).

## github_issue - Cline, ToolHive, Best-of, MCP.so, TensorBlock

1. Open the issue chooser (`gh issue create --repo <r>` lists templates, or read `.github/ISSUE_TEMPLATE/`).
2. Fill every template field from the kit. Show the issue; on approval create it with `gh issue create --repo <r> --title ... --body-file ...`.
3. ToolHive: wait for the `approved-for-pr` label before any PR. Cline: attach the 400x400 PNG logo and make sure README/llms-install.md lets Cline install the server unaided.

## web_form - community sites and Grok Bot

1. Open `submission_url` in the browser. If the form needs a login, ask the user to sign in in the browser pane; never create the account yourself.
2. Fill fields from the kit (respect limits: 100, 120, 200 chars). Decline paid upgrades unless the user opted in.
3. Screenshot or list the filled values, ask for approval, then submit. If a captcha appears, hand over to the user.
4. Record the confirmation page/URL. Grok Bot: the form accepts publisher terms, so the user clicks Submit.

## cli_publish - LobeHub, ClawHub

Install the CLI only with approval; the GitHub/ClawHub login is the user's step. Then publish from the repo and record the listing URL.

## vendor_portal - Claude, ChatGPT, Microsoft, AWS, Cursor, Vercel, Coze, Kimi, Muse, HubSpot

The agent prepares; the user submits. Produce `<repo>/.mcp-submit/portal-<id>.md` with every field the portal asks for, pre-filled and within limits, plus a checklist of what the user must do (verification, uploads, test account, acknowledgements). For Claude see `claude-directory.md`. For ChatGPT also draft five should-work and three should-not-work test cases and note the `/.well-known/openai-apps-challenge` file.

## interest_form / email - Google, Meta, Figma, Canva, Composio, Perplexity, Langdock, OpenBot

Draft the form answers or email in `<repo>/.mcp-submit/`. Emails are sent only after the user approves the final text and recipient, or the user sends it themself.

## none

Nothing to submit. Note in the report what route exists (e.g., registry import, claim a page later).
