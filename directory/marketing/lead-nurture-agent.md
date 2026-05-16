# Lead Nurture Agent

**Department:** Marketing / Sales
**Status:** In Build
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** N/A

## What it does
Runs long-term follow-up sequences against leads that aren't yet sales-ready, adapting messaging based on the lead's behavior signals (opens, clicks, replies, page visits). Bridges the gap between [[lead-capture-agent]] and [[lead-qualification-agent]] so leads don't decay in the CRM while reps focus on hot pipeline.

## When the client needs this
- Leads land in the CRM and go cold because no rep has bandwidth to nurture
- Generic drip sequences ignore behavior and feel impersonal
- Sales team only touches leads that are already hot
- Long sales cycles need touchpoints over months, not days
- Reactivation effort is reactive (dig through old leads) instead of continuous

## Inputs
- Leads created in CRM (typically from [[lead-capture-agent]])
- Behavior events: email opens, clicks, replies, page visits
- Lead score or qualification signal (optional, from [[lead-qualification-agent]])

## Outputs
- Adaptive email sequences sent on a behavior-driven cadence
- Status update written back to CRM when a lead engages
- Optional handoff signal to [[lead-qualification-agent]] when behavior indicates readiness

## Integrations
- CRM (Close, HubSpot, GHL)
- Email delivery (transactional or marketing platform)
- Behavior tracking (email platform analytics, web pixel)

## Impact
**Monthly savings:** TBD (no client deployment yet)
**Time saved:** TBD
**Other gains:** Pipeline doesn't decay; leads stay touched without rep involvement

## Common variations
- Multi-segment sequences (vertical, ICP, or source-based branching)
- Sales-rep ghost-write mode (sequences sent from a rep's identity)
- Tight integration with [[sales-call-prep-agent]] so a sales call references the nurture history
- Mid-sequence escalation when a hot signal fires

## Build complexity notes
Tier 2 because behavior-trigger mapping and copy customization vary per client. The sequence engine is reusable; per-client work is copy plus segment rules.
