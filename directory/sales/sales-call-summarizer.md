# Sales Call Summarizer Agent

**Department:** Sales
**Status:** Roadmap
**Build Complexity:** Tier 1 (template deploy)
**Build Pack:** TBD
**Featured Client:** Social Scout

## What it does
Pulls sales call transcripts, generates structured summaries (prospect profile, pain points, objections, next steps, deal signals), and routes them to the assigned account manager, closer, or sales engineer within minutes of the call ending.

## When the client needs this
- Reps re-watch full call recordings to brief teammates
- Account managers receive zero context before a client kickoff
- Manager call reviews take hours per rep per week
- Handoffs between setter, closer, and AM lose information

## Inputs
- Transcripts from Fathom, Fireflies, Otter, Read.ai
- Native Zoom / Google Meet recordings (with transcription layer)
- Manual upload fallback for in-person or off-platform calls

## Outputs
- Structured summary delivered to Slack and pinned to CRM contact
- Action items extracted and assigned to owners
- Optional: deal-stage transition suggested for [[lead-status-auto-update]]
- Optional: auto-drafted follow-up email in rep's voice

## Integrations
- Fathom, Fireflies, Otter, Read.ai, Zoom, Google Meet
- Slack, CRM (Close, HubSpot, GHL)
- LLM provider (OpenRouter / Anthropic)

## Impact
**Monthly savings:** $1,800-3,000 (assumes 10-25 calls/week, 30-45 min/call saved on rewatch + briefing)
**Time saved:** 12-20 hours/week
**Other gains:** Faster, cleaner handoffs; managers coach without sitting in every call; consistent CRM notes

## Common variations
- Multi-stage templates (qualification vs demo vs close call use different summary structures)
- Coaching mode (flags objections handled poorly for manager review)
- Auto-draft follow-up email based on call content and rep's writing samples
- Multi-language transcript support

## Build complexity notes
Tier 1 if using an existing transcript tool. Tier 2 if recording infrastructure needs setup or coaching/email-drafting modes are added. Pairs with [[lead-status-auto-update]] (feeds outcome signals) and [[capacity-based-lead-router]] (assigns next step).
