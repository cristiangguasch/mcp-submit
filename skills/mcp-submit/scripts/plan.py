#!/usr/bin/env python3
"""Filter the directory list against a listing kit, print a phased plan, and create/merge the ledger.

Usage:
  python3 plan.py --kit .mcp-submit/kit.json [--ledger .mcp-submit/ledger.json] [--include-paid] [--json]
  python3 plan.py --status --ledger .mcp-submit/ledger.json

Only the standard library is used.
"""
import argparse, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIRS = os.path.join(HERE, "..", "references", "directories.json")

PHASE_NAMES = {
    1: "Phase 1 - Official MCP Registry (+ Glama)",
    2: "Phase 2 - Community directories and GitHub lists",
    3: "Phase 3 - Developer-tool catalogues",
    4: "Phase 4 - Reviewed AI marketplaces (user submits)",
    5: "Phase 5 - Partner programmes, interest forms, email",
}
NEEDS_PACKAGING = {
    "claude-plugin-directory": "a Claude plugin (.claude-plugin/plugin.json)",
    "cursor-marketplace": "a Cursor plugin (.cursor-plugin/plugin.json)",
    "grok-build-plugin-marketplace": "a plugin repo with .mcp.json",
    "gemini-cli-extensions": "gemini-extension.json + repo topic gemini-cli-extension",
    "clawhub": "an OpenClaw skill or plugin package",
    "kimi-plugin-marketplace": "a Kimi plugin",
}
TERMINAL = {"live", "rejected", "skipped_by_user"}


def load(p):
    with open(p) as f:
        return json.load(f)


def decide(d, kit, include_paid):
    """Return (action, reason). action: do | recheck | skip."""
    st = kit.get("server_type", "remote")
    status = d["status"]
    if status == "closed":
        return "skip", "closed to submissions"
    if status == "no_submission":
        return "skip", "no submission route (curated/indexed by the site itself)"
    if status == "not_open":
        return "skip", "not open to vendors yet"
    if status == "paused":
        return "skip", "submissions paused; the Official MCP Registry entry covers it when it reopens"
    if status == "paid_only" and not include_paid:
        return "skip", "paid only (re-run with --include-paid if the user wants it)"
    if d["server_types"] == "remote" and st == "local":
        return "skip", "accepts hosted (remote) servers only"
    if d["server_types"] == "local" and st == "remote":
        return "skip", "accepts locally installed servers only"
    if d["needs_public_repo"] and not kit.get("repo_public"):
        return "skip", "needs a public GitHub repository"
    if d["id"] == "hubspot-agent-marketplace" and not kit.get("connects_to_hubspot"):
        return "skip", "only for servers that connect to HubSpot itself"
    if d["id"] == "google-connected-apps" and kit.get("us_developer") is False:
        return "skip", "preview open to US developers only"
    if d["id"] in ("official-mcp-registry", "toolsdk-mcp-registry") and st == "local" and not kit.get("packages"):
        return "skip", "local servers need an npm, PyPI or Docker package"
    if d["group"] in ("ai_marketplace",) and st != "local" and kit.get("auth") == "api_key" and d["id"] in (
        "chatgpt-apps-directory", "claude-connectors-directory", "microsoft-365-agent-store"):
        return "recheck", "requires OAuth (or no sign-in) for user data; API-key auth is not accepted"
    if status == "broken":
        return "recheck", "submit form was broken when last checked; re-check before trying"
    if d["id"] in NEEDS_PACKAGING and not kit.get("ships_plugin"):
        return "recheck", "needs " + NEEDS_PACKAGING[d["id"]] + " - offer to create it"
    if status == "stalled":
        return "do", "maintainer has not merged in months; submit last"
    return "do", ""


def traffic_value(r):
    t = r.get("monthly_traffic")
    if not t:
        return -1.0
    if t.startswith("<"):
        return 0.5
    return float(t.rstrip("Kk"))


def merge_ledger(path, rows):
    led = {"updated": None, "entries": {}}
    if path and os.path.exists(path):
        led = load(path)
    now = datetime.date.today().isoformat()
    for r in rows:
        e = led["entries"].get(r["id"])
        if e is None:
            led["entries"][r["id"]] = {
                "name": r["name"], "state": "planned" if r["action"] != "skip" else "skipped",
                "reason": r["reason"], "submitted_on": None, "submission_link": None,
                "listing_url": None, "notes": "",
            }
        elif e["state"] in ("planned", "skipped"):
            e["state"] = "planned" if r["action"] != "skip" else "skipped"
            e["reason"] = r["reason"]
    led["updated"] = now
    if path:
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, "w") as f:
            json.dump(led, f, indent=2, ensure_ascii=False)
    return led


def print_status(led):
    groups = {}
    for k, e in led["entries"].items():
        groups.setdefault(e["state"], []).append((k, e))
    order = ["live", "submitted", "in_review", "needs_user", "planned", "rejected", "skipped", "skipped_by_user"]
    for s in order + sorted(set(groups) - set(order)):
        if s not in groups:
            continue
        print(f"\n## {s} ({len(groups[s])})")
        for k, e in groups[s]:
            link = e.get("listing_url") or e.get("submission_link") or ""
            extra = f" - {e['reason']}" if s.startswith("skipped") and e.get("reason") else ""
            print(f"- {e['name']} {link}{extra}".rstrip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kit")
    ap.add_argument("--ledger")
    ap.add_argument("--include-paid", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()

    if a.status:
        if not a.ledger or not os.path.exists(a.ledger):
            sys.exit("ledger not found")
        print_status(load(a.ledger))
        return
    if not a.kit:
        sys.exit("--kit is required")

    kit = load(a.kit)
    dirs = load(DIRS)["directories"]
    rows = []
    for d in dirs:
        action, reason = decide(d, kit, a.include_paid)
        rows.append({**{k: d[k] for k in ("id", "name", "phase", "method", "actor", "prerequisites",
                                            "submission_url", "pricing", "approval_time", "notes",
                                            "monthly_traffic", "domain_rating")},
                     "action": action, "reason": reason})

    if a.ledger:
        merge_ledger(a.ledger, rows)

    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return

    for ph in sorted(PHASE_NAMES):
        sel = [r for r in rows if r["phase"] == ph and r["action"] != "skip"]
        ids = {r["id"] for r in sel}
        sel.sort(key=lambda r: (any(p in ids for p in r["prerequisites"]),
                                -traffic_value(r), -(r["domain_rating"] or 0)))
        if not sel:
            continue
        print(f"\n## {PHASE_NAMES[ph]}")
        for r in sel:
            flag = " [RECHECK]" if r["action"] == "recheck" else ""
            pre = f" (after: {', '.join(r['prerequisites'])})" if r["prerequisites"] else ""
            why = f" - {r['reason']}" if r["reason"] else ""
            dr = r["domain_rating"] if r["domain_rating"] is not None else "n/a"
            metrics = f"traffic {r['monthly_traffic'] or 'n/a'}, DR {dr}"
            print(f"- {r['name']}{flag}: {metrics}; {r['method']}, {r['actor']}, {r['approval_time'] or 'time n/a'}{pre}{why}\n  {r['submission_url'] or ''}")
    skipped = [r for r in rows if r["action"] == "skip"]
    print(f"\n## Skipped ({len(skipped)})")
    for r in skipped:
        print(f"- {r['name']}: {r['reason']}")
    n = len(rows) - len(skipped)
    print(f"\n{n} to work on, {len(skipped)} skipped, {len(rows)} total.")


if __name__ == "__main__":
    main()
