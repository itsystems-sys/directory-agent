# Lead Qualification Agent

**Department:** Sales
**Status:** In Build
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** N/A

## What it does
Scores incoming leads against deterministic rules (ICP fit, validation checks, spam filters), classifies them as qualified, needs-review, or spam, updates the CRM, and notifies sales. No AI inference for scoring, so the same input always produces the same output. Runs after [[lead-capture-agent]] in the pipeline and feeds [[capacity-based-lead-router]] for routing.

## When the client needs this
- Sales reps waste time on spam or unfit leads
- "Qualified" is an opinion, not a definition (every rep scores differently)
- Lead routing happens before scoring, so unfit leads still get assigned
- Founder is asked weekly "why are we getting these leads?" with no audit trail
- Compliance and audit require explainable scoring (deterministic beats LLM)

## Inputs
- Lead record from [[lead-capture-agent]] or direct CRM webhook
- Scoring rules and ICP definition (config files: scoring_rules.json, icp.json)
- Webhook signature secret (HMAC-SHA256)

## Outputs
- Qualification status (qualified / needs_review / spam) with score and reasons
- Risk flags and recommended action
- CRM record updated with status and score
- Slack or email notification to the routing layer
- Execution log entry (auditable, in-memory rolling)
- Operations dashboard view of recent qualifications

## Integrations
- Close, HubSpot (pluggable CRM adapter, register more via API)
- Slack, Email (pluggable notification providers)
- FastAPI backend + static HTML/CSS/ES module frontend

## Impact
**Monthly savings:** TBD (no client deployment yet)
**Time saved:** TBD
**Other gains:** Deterministic, explainable scoring (auditable for compliance); spam never reaches reps; ambiguous leads land in needs-review instead of being auto-rejected

## Common variations
- Multi-product ICP (different scoring per product line)
- Vertical-specific rule packs (agency vs SaaS vs ecom)
- Manual override layer (sales manager can re-score)
- Add an AI-enrichment pre-pass before deterministic scoring (Tier 3 add-on)

## Build complexity notes
Tier 2 because scoring rules and ICP definition are bespoke per client. The qualification engine, adapters, and notification stack are reusable; per-client work is the rules JSON and adapter selection. Pairs with [[lead-capture-agent]] (input) and [[capacity-based-lead-router]] (downstream routing).
