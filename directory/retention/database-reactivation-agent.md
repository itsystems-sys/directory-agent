# Database Reactivation Agent

**Department:** Retention
**Status:** In Build
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** N/A

## What it does
Mines the CRM for cold leads (no contact in 60+ days) and runs a personalized 3-email reactivation sequence drafted by Claude. Each email is written back to the contact's CRM timeline as an activity. Honors exclusion rules (Do Not Contact, prior replies, appointment set, recently contacted) so nothing inappropriate goes out.

## When the client needs this
- A book of dead leads is wasting in the CRM
- Outbound team focuses on net-new and has no time for reactivation
- Manual reactivation campaigns are one-and-done, never sustained
- Past reactivation attempts emailed unsubscribed contacts (compliance risk)
- The CRM has hundreds of leads who said "not now" and were never followed up

## Inputs
- CRM contacts (pulled via Close, HubSpot, or JSON mock for demos)
- Cold-lead filter rules (config/filter.yaml: 60+ day stale plus cold status)
- Anthropic API key for email drafting
- Local SQLite state DB (sequence step / status / history)

## Outputs
- Drafted 3-step email sequence per cold lead, personalized to history
- Emails written back to CRM contact timeline as activities
- Step-by-step state tracking in SQLite (qualified, step 1, step 2, step 3, reactivated, or breakup)
- Outbox folder of all sent emails for inspection and QC
- Status dashboard via CLI (cold count, in-sequence count, reactivated count)

## Integrations
- Close CRM (live-verified)
- HubSpot CRM (spec-driven, fixture-tested)
- Anthropic Claude (email drafting)
- Local SQLite

## Impact
**Monthly savings:** TBD (no client deployment yet)
**Time saved:** TBD
**Other gains:** Compliance-safe reactivation (exclusion paths covered for DNC, prior replies, scheduled appointments, already-sent); auditable per-lead state; deterministic test fixtures for QA

## Common variations
- Different sequence length (5-step instead of 3-step)
- Industry-specific copy templates (ecom vs B2B vs services)
- Reply-handler agent that takes over when a lead engages
- Multi-CRM consolidation (merge cold leads across 2+ CRMs)

## Build complexity notes
Tier 2 because the CRM adapter and exclusion rules need calibration per client. Email drafting prompt is reusable; per-client work is filter rules, exclusion taxonomy, and CRM-specific custom fields. Demo-ready out of the box via the JSON mock CRM.
