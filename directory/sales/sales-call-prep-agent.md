# Sales Call Prep Agent

**Department:** Sales
**Status:** In Build
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** N/A

## What it does
Researches a sales prospect before a scheduled call and produces a focused, sourced briefing the rep can read in under 3 minutes. Pulls the lead from HubSpot or Close, runs web research via Tavily, and uses an LLM to compile a structured briefing with citations the rep can defend on the call.

## When the client needs this
- Reps walk into discovery calls cold (no research, no context)
- Prep time gets cut because pipeline volume outpaces capacity
- Briefing quality is inconsistent (some reps research, some don't)
- Calls open weak because the rep doesn't know the prospect's business
- Manager review of call prep is non-existent

## Inputs
- Prospect record from HubSpot or Close (auto-fetch by recent contact)
- Manual entry fallback (name + company + title)
- Pre-call window (briefing requested N minutes before scheduled call)

## Outputs
- Markdown briefing: prospect profile, company snapshot, recent signals, talking points, sourced citations
- Download as .md from the same view
- Optional: pinned to CRM contact record

## Integrations
- HubSpot, Close CRM
- OpenRouter (LLM access, default `anthropic/claude-sonnet-4.5`)
- Tavily (web search and fetch)
- Streamlit web UI

## Impact
**Monthly savings:** TBD (no client deployment yet)
**Time saved:** TBD
**Other gains:** Reps open calls warm; managers get consistent prep quality; founders stop being the only person who researches before pitches

## Common variations
- Pre-call email-prep variant (briefing pasted into rep's calendar invite)
- Industry-tuned briefings (SaaS prospect vs agency prospect formats differ)
- Multi-rep mode (briefing tailored per assigned rep's strengths)
- Direct CRM pinning via private notes

## Build complexity notes
Tier 2 because briefing structure and source rules are customized per client in `CLAUDE.md`. The web research + LLM loop is reusable; per-client work is briefing format and which sources count. Distinct from [[sales-call-summarizer]] which runs after the call.
