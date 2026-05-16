# Email Flow Strategy Generator Agent

**Department:** Fulfillment
**Status:** Roadmap
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** Fluid Creatives

## What it does
Takes client data, brand voice samples, and product info, then generates complete email flow strategies (welcome, abandoned cart, post-purchase, win-back) in client-ready format with copywriting that matches tone of voice.

## When the client needs this
- Agency pays specialists $100-150 per flow setup
- Flow strategy turnaround is 3+ days due to specialist backlog
- Brand voice consistency depends on which contractor wrote it
- Founder QC is the only quality gate
- Tried building own AI version and couldn't get formatting right

## Inputs
- Client brand voice samples and existing email archive
- Product catalog and category info
- Existing flow audit (for migration scenarios)
- Vertical category and customer journey notes

## Outputs
- Full flow strategy doc per flow type
- Email-by-email copy in client tone
- Triggers, delays, and branching logic specified
- Ready for QC review and deployment to email platform

## Integrations
- LLM provider (OpenRouter / Anthropic)
- Klaviyo, Mailchimp, ActiveCampaign (for direct deployment if added)
- Google Docs or Notion for output delivery

## Impact
**Monthly savings:** $1,800-4,200 (assumes 15-30 flows/month replacing $120-140 specialist cost)
**Time saved:** Strategy turnaround drops from 3 days to same day
**Other gains:** Consistent brand voice across flows, scalable QC, founder gets time back for strategy rather than writing

## Common variations
- Vertical-specific output (ecom vs SaaS vs B2B service)
- Multi-language output for global brands
- Direct-to-Klaviyo deployment with flow logic auto-built (Tier 3 add-on)
- Subject line and preview text variants for A/B

## Build complexity notes
Tier 2 because brand voice tuning per agency takes prompt iteration. Output format is reusable; voice calibration and product taxonomy are the customization. Adding direct platform deployment pushes to Tier 3.
