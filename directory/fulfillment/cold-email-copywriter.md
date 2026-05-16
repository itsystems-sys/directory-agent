# Cold Email Copywriter Agent

**Department:** Fulfillment
**Status:** Roadmap
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** TBD

## What it does
Generates cold outbound email sequences for B2B prospecting and agency outreach. Personalizes per-prospect using enrichment data, structures multi-step sequences (initial + follow-ups + breakup), and outputs ready for direct send via the client's sending platform.

## When the client needs this
- Agency or sales team pays $50-150 per sequence to freelance copywriters
- Reply rates are inconsistent — quality depends on which writer was on it
- Personalization at scale is manual and slow (one-by-one mail merge field edits)
- Sequences feel templated and burn the domain reputation
- Sales team rewrites sequences themselves and burns selling time

## Inputs
- ICP definition and offer / value prop
- Prospect list with enrichment fields (role, company, recent activity)
- Voice samples from sender (founder, BDR, account exec)
- Sending platform constraints (length caps, link/attachment rules)
- Optional: existing winning sequences for reference

## Outputs
- Full multi-step sequence (typically 3-5 emails) with subject + body
- Per-prospect personalization tokens filled in
- Spintax or variant lines for deliverability
- CSV or direct push to sending platform

## Integrations
- LLM provider (OpenRouter / Anthropic)
- Sending platforms: Instantly, Smartlead, Lemlist, Apollo, Outreach
- Enrichment: Clay, Apollo, Clearbit
- Output: CSV, Google Sheets, or direct API push

## Impact
**Monthly savings:** TBD
**Time saved:** TBD
**Other gains:** Higher reply rates from real personalization, protected sender reputation, sales team stays in the pipeline not the editor

## Common variations
- Sender-voice cloned per individual (founder vs BDR vs AE)
- Vertical-tuned ICP language (agency-to-agency, SaaS, local service)
- Reply-triage handoff (auto-classifies replies and routes hot ones to sales)
- LinkedIn DM variant (same engine, different format constraints)

## Build complexity notes
Tier 2 because the engine generalizes well; per-client work is voice samples, ICP messaging, and enrichment field mapping. Adding reply-triage or direct CRM logging pushes toward Tier 3.
