# Lead Capture Agent

**Department:** Marketing
**Status:** In Build
**Build Complexity:** Tier 1 (template deploy)
**Build Pack:** TBD
**Featured Client:** Social Scout, KS Media

## What it does
Ingests leads from ad platforms, lead magnets, and booking links, then routes them into the CRM with the correct status, source tag, and owner. Triggers downstream notifications and sequences so sales reacts within seconds, not hours.

## When the client needs this
- Lead opt-ins are being manually moved into the CRM
- Leads sit in inboxes or sheets before reaching sales
- Source attribution is messy or missing
- New campaign launches break the intake flow
- Reps complain they "didn't see the lead"

## Inputs
- Meta and Google ad form submissions
- Lead magnet form fills (Typeform, Tally, native landing pages)
- Calendly / Cal.com bookings
- Webinar registrations

## Outputs
- Lead created in CRM with proper status, source tag, owner
- Instant Slack notification to sales team
- Trigger fires for downstream nurture or qualification sequences
- Optional enrichment payload attached to lead record

## Integrations
- Meta Lead Ads, Google Ads, Typeform, Tally, Calendly, Cal.com
- Close, HubSpot, Pipedrive, GHL
- Slack, Airtable
- Optional: Clearbit, Apollo for enrichment

## Impact
**Monthly savings:** $800-1,500 (assumes 50-200 leads/week, replaces 5-10 hrs/wk of manual entry at $20-30/hr)
**Time saved:** 5-10 hours/week
**Other gains:** Zero lost leads, accurate source attribution, response time drops from hours to seconds

## Common variations
- Multi-brand routing (different CRMs or pipelines per brand)
- Lead score injected at creation time
- Enrichment via Clearbit or Apollo before CRM creation
- Hot-lead fast lane (sub-30-second response trigger for high-intent leads)

## Build complexity notes
Tier 1 because the pattern is standardized across CRMs. The work is mapping form fields to CRM fields, choosing the status taxonomy, and wiring the notification channels. Often deployed alongside [[lead-status-auto-update]] for full top-of-funnel automation. Hands off to [[lead-qualification-agent]] for deterministic scoring before routing.
