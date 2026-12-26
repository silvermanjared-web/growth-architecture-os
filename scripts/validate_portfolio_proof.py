from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "docs/executive-portfolio-index.md",
    "docs/proof-ledger.md",
    "docs/capability-catalog.md",
    "docs/federation-status.md",
    "docs/private-scale-public-proof.md",
    "scenarios/README.md",
    "architecture-decisions/README.md",
    "assets/jared-growth-systems-architecture.svg",
    "assets/portfolio-status-strip.svg",
    "data/capability-catalog.json",
    "RELEASE.md",
    "_meta/content-map.json",
]

missing = [path for path in REQUIRED if not (ROOT / path).exists()]
if missing:
    raise SystemExit(f"missing portfolio proof artifacts: {missing}")

catalog = json.loads((ROOT / "data/capability-catalog.json").read_text())
members = catalog.get("members", [])
if len(members) != 6:
    raise SystemExit(f"expected 6 federation members, found {len(members)}")

names = {member["member"] for member in members}
if len(names) != len(members):
    raise SystemExit("duplicate federation member")

for member in members:
    if not member.get("capabilities"):
        raise SystemExit(f"member has no capabilities: {member['member']}")

featured = json.loads((ROOT / "_meta/content-map.json").read_text())["featured"]
for name in ("campaign", "renewal", "voice", "scope", "event_checks", "brief"):
    if not (ROOT / featured[name]).is_file():
        raise SystemExit(f"missing featured page: {name}")

claims = ROOT / "00-positioning/claims"
registry = json.loads((claims / "claims-registry.json").read_text())["claims"]
by_id = {c["id"]: c for c in registry}
aliases = json.loads((claims / "intent-aliases.json").read_text())
routes = {r["route_id"]: r for r in map(json.loads, (claims / "semantic-routes.jsonl").read_text().splitlines())}
for topic in ("media_buying", "creative", "crm_email", "measurement", "omnichannel", "discovery", "delivery"):
    route_id = "b2b_" + topic
    claim = by_id["b2b." + topic]
    if claim["metric"] is not None or claim["causal_state"] != "scope_only":
        raise SystemExit(f"review the evidence before publishing outcomes for {topic}")
    if not aliases.get(route_id) or claim["id"] not in routes[route_id]["primary_claim_ids"]:
        raise SystemExit(f"missing evidence route for {topic}")

print("portfolio proof layer validation passed")
