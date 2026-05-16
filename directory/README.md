# DobotAI Agent Directory

The full library of AI agents DobotAI builds, organized by business department. Each agent is a productized unit with a Build Pack, integrations, impact estimates, and a complexity tier that maps to retainer pricing.

This directory is the spine of the fractional AI engineer offering. It drives sales (department map audit), the specialist's build queue, and the content engine (YouTube, Skool, course).

Status is joined to GitHub state via `python execution/directory_agent_index.py --sync-github`. Agent code repos live at [github.com/itsystems-sys](https://github.com/itsystems-sys).

---

## How to use this directory

**For sales:** During the AI Agent Department Map audit, match the prospect's manual processes to agents in this directory. Sum the monthly savings to build the case.

**For the specialist:** This is the canonical list of agents to build, document, and maintain. Roadmap agents are next-in-queue priorities.

**For content:** Every agent here becomes a YouTube long-form, shorts series, Skool module, and course lesson once its Build Pack ships.

---

## Agents by Department

### Marketing
- [Lead Capture Agent](marketing/lead-capture-agent.md) - Tier 1, In Build. Ingests ad and form leads, routes to CRM with source tagging.
- [Content Repurpose Agent](marketing/content-repurpose-agent.md) - Tier 2, In Build. Long-form video to short clips with Claude-driven moment selection.
- [Lead Nurture Agent](marketing/lead-nurture-agent.md) - Tier 2, In Build. Behavior-adaptive long-term follow-up sequences.
- [Lead Status Auto-Update](marketing/lead-status-auto-update.md) - Tier 1, Roadmap. Updates CRM status automatically based on activity signals.

### Sales
- [Sales Call Prep Agent](sales/sales-call-prep-agent.md) - Tier 2, In Build. Pre-call prospect research and briefing generator.
- [Lead Qualification Agent](sales/lead-qualification-agent.md) - Tier 2, In Build. Deterministic, rule-based qualification with CRM and Slack/Email.
- [Sales Call Summarizer](sales/sales-call-summarizer.md) - Tier 1, Roadmap. Generates structured summaries from call transcripts.
- [Capacity-Based Lead Router](sales/capacity-based-lead-router.md) - Tier 2, Roadmap. Assigns leads based on rep capacity tracked in Airtable.
- [Sales Performance Dashboard](sales/sales-performance-dashboard.md) - Tier 2, Roadmap. Live sales metrics dashboard with anomaly alerts.

### Onboarding
- [Client Onboarding Sequence](onboarding/client-onboarding-sequence.md) - Tier 1, Roadmap. Multi-step automated onboarding from deal-won to Day 7.
- [Client Fulfillment Integration](onboarding/client-fulfillment-integration.md) - Tier 3, Roadmap. Tech buildout for new agency clients.

### Fulfillment
- [Email Flow Strategy Generator](fulfillment/email-flow-strategy-generator.md) - Tier 2, Roadmap. Generates client-ready email flow strategies in brand voice.
- [Weekly Client Report Generator](fulfillment/weekly-client-report-generator.md) - Tier 1, Roadmap. Auto-generates branded performance reports.

### Retention
- [Database Reactivation Agent](retention/database-reactivation-agent.md) - Tier 2, In Build. Mines CRM for cold leads, runs 3-email reactivation sequence.

### Internal Ops
- [CRM Migration & Cleanup](internal-ops/crm-migration-cleanup.md) - Tier 3, Roadmap. Migrates and cleans data between CRM platforms.

---

## Complexity Tiers to Retainer Tiers

| Tier | Build Time | Customization | Fits Retainer |
|------|-----------|---------------|---------------|
| Tier 1 (template deploy) | Under 1 week | Field mapping, content | Starter |
| Tier 2 (light customization) | 1-2 weeks | Integration + prompt tuning + business rules | Growth |
| Tier 3 (custom build) | 3+ weeks | Custom architecture, heavy discovery | Partnership |

---

## Adding a new agent

1. Copy `_template.md` into the right department folder, rename to `agent-name.md`
2. Fill in every section (no TBDs that aren't real TBDs)
3. Add a link to this README under the correct department
4. Hand off the Build Pack to content team for YouTube + Skool extraction

When the agent's code repo is published to `github.com/itsystems-sys`, status flips automatically on the next `--sync-github` run:
- Repo exists, no GitHub release: `In Build`
- Repo exists, has GitHub release: `Built`
- No repo: `Roadmap`

---

## Status legend

- **Built:** Production code shipped to GitHub with a tagged release; Build Pack complete
- **In Build:** Production code exists on GitHub, no release yet
- **Roadmap:** Identified, not yet built (no GitHub repo)

---

## v1 Stats

- 15 agents catalogued across 6 departments (Retention now activated)
- 6 currently In Build (GitHub repo exists, no release)
- 9 currently Roadmap (awaiting build)
- Target by Month 3: 20+ agents catalogued, every In Build entry tagged as a release and promoted to Built

---

## Roadmap Priorities (next agents)

Based on department coverage gaps and case study leverage:

1. KPI Alert Agent (Retention)
2. Renewal Sequence Agent (Retention)
3. Upsell Opportunity Identifier (Retention)
4. Ad Copy Generation Agent (Marketing)
5. Slack Q&A Bot for Clients (Fulfillment)
6. No-Show Recovery Agent (Sales)
7. Demo Booking Confirmation Agent (Sales)
8. Hiring Pipeline Agent (Internal Ops)
9. Finance Ops Reconciliation Agent (Internal Ops)
