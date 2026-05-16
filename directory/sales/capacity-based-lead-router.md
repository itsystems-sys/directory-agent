# Capacity-Based Lead Router Agent

**Department:** Sales / Onboarding
**Status:** Roadmap
**Build Complexity:** Tier 2 (light customization)
**Build Pack:** TBD
**Featured Client:** Social Scout

## What it does
Tracks current load per account manager or rep in Airtable, then assigns each new lead or client to the team member with available capacity. Honors skill match, territory rules, and priority tiers so the right person gets the right opportunity.

## When the client needs this
- Lead distribution is "whoever Slacks first"
- Some reps drown while others sit empty
- Managers manually re-balance assignments every Monday
- Skill mismatches happen because rules aren't enforced
- VIP leads sometimes land on junior reps

## Inputs
- New lead created in CRM (or new client closed-won)
- Current capacity per AM/rep from Airtable workload table
- Skill, territory, and priority metadata per team member
- Manual override hooks for special cases

## Outputs
- Assigned owner set in CRM
- Slack DM to assigned rep with full lead context
- Airtable workload count incremented
- Audit log entry of the routing decision and why

## Integrations
- CRM (Close, HubSpot, GHL, Pipedrive)
- Airtable (or alternative workload tracker)
- Slack
- Optional: Notion or Coda for handoff briefs

## Impact
**Monthly savings:** $800-1,500 (assumes ops manager spends 3-5 hrs/wk on assignments, fully eliminated)
**Time saved:** 12-20 hours/month at the manager level
**Other gains:** No more burnout from imbalanced load, predictable capacity planning, faster initial lead response

## Common variations
- Round-robin within skill match (fairer rotation among qualified reps)
- VIP priority tier (high-value leads route to senior reps regardless of capacity)
- Auto-escalation (lead bounces back to pool if rep idle 24+ hours)
- Multi-product routing (leads route to reps based on product line interest)

## Build complexity notes
Tier 2 because the capacity logic is bespoke per business. What counts as "load," skill taxonomy, escalation rules all differ. The routing engine is reusable; the business rules layer is the customization.
