# Lead Status Auto-Update Agent

**Department:** Marketing / Sales
**Status:** Roadmap
**Build Complexity:** Tier 1 (template deploy)
**Build Pack:** TBD
**Featured Client:** Social Scout, KS Media

## What it does
Watches lead activity (email replies, calendar bookings, call outcomes, no-show signals) and updates CRM status automatically. The pipeline reflects reality without anyone clicking a status dropdown.

## When the client needs this
- Pipeline statuses are stale and reps forget to update
- Lost leads sit in Open status for weeks
- Managers can't trust dashboards because data is dirty
- Reps spend 20+ minutes/day moving cards manually
- Forecasting is unreliable

## Inputs
- Email reply detection (Gmail, Outlook)
- Calendar bookings, reschedules, cancellations
- Call outcome logs (manual or auto from summarizer)
- No-show and ghost signals
- Form re-submissions or re-engagement events

## Outputs
- CRM status field updated in real time
- Activity timeline entry logged with reason
- Optional: Slack alert when lead enters high-priority state (e.g., booked demo, became unresponsive)

## Integrations
- Close, HubSpot, Pipedrive, GHL
- Gmail / Google Workspace, Outlook
- Calendly, Cal.com, native CRM calendars
- Slack

## Impact
**Monthly savings:** $1,200-2,000 (assumes 3-5 reps, $20/hr, 15-20 mins/rep/day saved on CRM hygiene)
**Time saved:** 10-15 hours/week across sales team
**Other gains:** Pipeline data managers actually trust, fewer "what's the status of X" pings, accurate forecasting

## Common variations
- Multi-stage pipeline (status changes across qualification → proposal → close)
- Reactivation triggers (cold leads moved when they re-engage)
- Velocity flags (leads stuck in a stage too long get auto-flagged)

## Build complexity notes
Tier 1 because the pattern is well-known. Customization is mapping activity types to status transitions in the specific CRM. Pairs well with [[sales-call-summarizer]] which feeds high-quality outcome signals.
