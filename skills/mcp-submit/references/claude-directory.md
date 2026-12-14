# Claude Connectors and Plugin Directory - preparation notes

Checked 2026-12-14 against Anthropic's docs. All links are in `links.md`.

## Three ways users get your server into Claude

| | Custom connector | Directory connector | Directory plugin |
|---|---|---|---|
| Gives Claude | tools | tools | tools + skills, commands, agents, hooks |
| Review | none | automated scan; human for some, always for Verified | automated + human for every new listing |
| Discovery | user pastes URL / install link; never suggested | browse + Claude can suggest it in chat | browse (Customize > Plugins, `/plugin`); not suggested in chat |
| Needs | remote server | paid plan + review | GitHub repo (public before going live) + paid plan |

Submit the connector first, then the plugin if you have workflow know-how worth packaging; one org submitting both can pair them.

## Connector requirements (before opening the portal)

- Remote server over `https://`.
- Added to Claude as a custom connector, and every tool run from a conversation (the portal asks you to confirm).
- Every tool has a `title` and a read-only or destructive annotation.
- OAuth 2.0 if any tool acts on a user's account.
- Documentation URL, privacy policy URL, support contact, icon.
- Submitted from Pro, Max, Ultra, Team or Enterprise; on Team/Enterprise an Owner (or, on Enterprise, a member with the Directory permission). The listing belongs to that org.

## Portal: https://claude.ai/directory/manage > Submit new > MCP connector

1. Connection - server URL(s)
2. Tools - review; fix missing titles/annotations on the server
3. Listing - name <=100 chars, one-liner <=200, description <=2,000, 1-5 categories, links, icon, URL slug (permanent once published)
4. Use cases - what users do, prerequisites, read vs write
5. Company - who you are, review contact
6. Authentication
7. Data handling - own API? health data? paid content?
8. Test & launch - confirm all tools run; no credentials (reviewers ask by email if needed)
9. Compliance - seven required acknowledgements (user only)
10. Review and submit

Statuses: Draft, In review, Changes requested, Not approved, Approved, Published (Approved goes live when someone selects Publish). Stuck: mcp-review@anthropic.com. Observed review times: 20 days, 33 days, 3-4 months.

Labels: Community by default; Anthropic picks listings for Verified review (no application). Verified *company* status is a separate request from the portal's Help and appeals menu (paid plan + proven domain).

## Plugin: Submit new > Plugin bundle

- Source is a GitHub repo (can be private while submitting, must be public before going live); must pass `claude plugin validate`.
- Name and description come from `plugin.json` and README; changes ship as new versions.
- First org to submit a repo folder owns the listing. Limit 10 submissions per org per day.

## Writing the listing so Claude's search finds it

From MCP Tower's ~500-prompt test (Nov 2026), unofficial:
- The name weighs most; known brands get searched by name.
- One-liner and tool names match as whole phrases in order (`update_flight_tracking` matches "flight tracking").
- Long description counts weakly; live tool descriptions on the server are ignored.
- So: put the buyer's exact task phrase in the one-liner and tool names. Keep the listing current.

## Rank

Directory rank = distinct Claude accounts that sent the server any MCP message in the last 30 days. Push existing customers to connect: link the listing from docs, onboarding and in-app help; use the custom install link until the listing is live.

## Portal pack the agent should produce

`.mcp-submit/portal-claude-connectors-directory.md` with: URL, tool table (name, title, annotation) with gaps flagged, name, one-liner (<=200, task phrase first), description (<=2,000), categories (1-5), links, slug suggestion, use cases, company and contact, auth summary, data-handling answers, and a checklist of the user-only steps (run every tool in Claude, acknowledgements, submit, Publish after approval).
