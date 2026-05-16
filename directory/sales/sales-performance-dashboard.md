# Sales Performance Dashboard Agent

**Department:** Sales / Internal Ops
**Status:** Roadmap
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** STAXX (Fractional CFO firm)

## What it does
Auto-aggregates sales activity into a live dashboard: discovery calls booked, qualified rate, offer rate, second-call show rate, deals closed, average sales cycle, deal size distribution, setup fees vs retainer split. Replaces gut-feeling decisions with real-time data.

## When the client needs this
- Sales decisions run on gut feeling
- Founder has no idea what the real qualified or close rate is
- Pipeline reviews take half a day to prep
- Forecasting is guesswork
- The CFO or founder has tried to build this for months without success

## Inputs
- CRM activity log (deals, stages, transitions)
- Calendar bookings (shows, no-shows, reschedules)
- Call outcomes (from [[sales-call-summarizer]] or manual)
- Deal values and product mix

## Outputs
- Live dashboard (Notion, Retool, or custom web app)
- Weekly summary digest to founder Slack
- Anomaly alerts when qualified rate drops or cycle elongates
- Optional: rep leaderboards and coaching flags

## Integrations
- CRM (Close, HubSpot, Pipedrive)
- Calendar, transcription tools
- Notion, Retool, or custom Next.js frontend
- Slack

## Impact
**Monthly savings:** $1,500-2,500 in saved analyst time; deal value lift from data-driven decisions is multiples larger
**Time saved:** 6-10 hours/week (analyst + founder combined)
**Other gains:** Forecasting accuracy, faster pipeline issue identification, better rep coaching loops

## Common variations
- SaaS metrics version (MRR, ARR, churn cohorts, expansion)
- Agency version (the original STAXX build)
- Outbound-focused (meetings booked, response rates, cadence performance)
- Multi-product (separate funnel views per product line)

## Build complexity notes
Tier 2 because data sources and metric definitions vary per business. Dashboard frontend is reusable; the data pipeline and metric logic are the customization. STAXX build took ~3 weeks; client had tried for over a year to build it themselves.
