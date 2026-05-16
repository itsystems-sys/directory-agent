# Social Caption Writer Agent

**Department:** Fulfillment
**Status:** Roadmap
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** TBD

## What it does
Generates organic social captions for Instagram, LinkedIn, X / Threads, and TikTok in client brand voice. Takes a content topic or asset (photo, video, blog post) and returns hook/body/CTA-structured captions matched to each platform's format.

## When the client needs this
- Agency pays $25-75 per caption to social media managers
- Content calendar requires 30-100+ captions/month per client
- Brand voice drifts when multiple writers contribute
- Hooks feel generic and engagement suffers
- Caption review is a daily fire for the account manager

## Inputs
- Brand voice samples and top-performing past posts
- Content topic, asset, or repurposed long-form source
- Target platform (each has different length / hook conventions)
- Content pillar / category for the post
- Optional: trending hooks or sound references

## Outputs
- Platform-formatted caption (hook + body + CTA)
- Hashtag set sized per platform convention
- Variant hooks (2-3) for testing
- Delivery to Notion, Google Sheets, or direct scheduling tool

## Integrations
- LLM provider (OpenRouter / Anthropic)
- Scheduling tools: Later, Buffer, Hootsuite, Metricool
- Output: Notion, Airtable, Google Sheets

## Impact
**Monthly savings:** TBD
**Time saved:** TBD
**Other gains:** Voice consistency across hundreds of posts, faster content calendar turnaround, account manager freed from daily caption duty

## Common variations
- Platform-specific (LinkedIn long-form thought leadership vs Instagram short)
- Repurpose mode (turns one long-form asset into platform-specific captions)
- Personal-brand mode (founder voice) vs brand-account mode
- Vertical-tuned (B2B service, DTC ecom, coach / creator, local service)

## Build complexity notes
Tier 2 because per-client work is voice samples, hashtag taxonomy, and pillar mapping. Adding direct scheduling-tool deployment or auto-pulling from a long-form source library pushes to Tier 3.
