# Weekly Client Report Generator Agent

**Department:** Fulfillment
**Status:** Roadmap
**Build Complexity:** Tier 1 (template deploy)
**Build Pack:** TBD
**Featured Client:** Roadmapped (extends STAXX dashboard pattern)

## What it does
Pulls performance data from client-facing systems (ad accounts, email platforms, CRM, analytics) and generates a branded weekly report with metrics, key insights, and recommended next steps. Lands in the client's inbox Monday morning.

## When the client needs this
- Account managers spend 1-3 hours per client compiling reports
- Reports are inconsistent in format and depth across clients
- Insights get watered down because AMs are rushing
- Client retention dips because they don't see weekly value
- Junior AMs miss the "so what" in the data

## Inputs
- Connected client tool accounts (Meta Ads, Google Ads, Klaviyo, GA4, CRM)
- Agency reporting template and brand assets
- Prior weeks' baselines for comparison
- Optional: AM commentary or notes to merge in

## Outputs
- Branded PDF or web report delivered Monday morning
- Slack summary to account manager with key callouts before client sees it
- Recommended next actions surfaced for AM review
- Historical archive stored for QBR prep

## Integrations
- Meta Ads, Google Ads, Klaviyo, GA4, CRM
- Notion, Retool, or PDF generation library
- Slack, email delivery
- Drive or cloud storage for archive

## Impact
**Monthly savings:** $2,000-4,800 (assumes 10-30 clients, 2 hrs/client/week saved at AM rates)
**Time saved:** 20-60 hours/week across AM team
**Other gains:** Consistent report quality, more retention touches per client, AMs spend time on strategy not data pulls

## Common variations
- White-label per agency brand
- Vertical-specific KPI sets (ecom vs lead gen vs SaaS)
- Auto-recommendation engine that flags what AM should act on
- Quarterly Business Review prep mode (compiles 13 weeks into one doc)

## Build complexity notes
Tier 1 if client tool stack is standard. Tier 2 if multi-vertical or custom KPI logic required. Tier 3 if auto-recommendation engine is built. Pairs with [[sales-performance-dashboard]] for internal-facing equivalent.
