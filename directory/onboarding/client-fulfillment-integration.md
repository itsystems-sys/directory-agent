# Client Fulfillment Integration Agent

**Department:** Onboarding / Fulfillment
**Status:** Roadmap
**Build Complexity:** Tier 3 (custom build)
**Build Pack:** TBD
**Featured Client:** Sell More Online (Evan)

## What it does
When the agency closes a new client, this agent handles the technical buildout: CRM setup, automation deployment, tool connections, tracking pixels, webhook wiring. The fulfillment team starts delivery with every system already live.

## When the client needs this
- Agency is bottlenecked by integration setup at every onboarding
- Fulfillment team waits days for "tech setup" before they can begin
- Integrations break post-handoff and clients lose trust
- Founder or senior engineer is the only person who can do tech setup
- Broken integrations make great sales calls feel like bait-and-switch

## Inputs
- New client signed and closed in CRM
- Client tool stack inventory (from [[client-onboarding-sequence]] intake form)
- Agency's standard automation library and templates
- Client API credentials and access tokens

## Outputs
- CRM provisioned and configured to agency standard
- Standard automations deployed and tested end-to-end
- Webhooks and integrations live with validation
- Handoff doc generated for fulfillment team
- Slack thread documenting what was built and any flags

## Integrations
- Varies heavily by client stack: Close, HubSpot, Klaviyo, GHL, Zapier, Make, custom APIs
- Internal: agency's automation library, template repository, deployment scripts

## Impact
**Monthly savings:** $3,000-6,000 in founder/senior engineering time (scales with client volume)
**Time saved:** 8-12 hours per client onboarded
**Other gains:** Predictable delivery start dates, fulfillment team starts on Day 1, no broken integrations damaging brand reputation

## Common variations
- White-label deployment (the agency's clients never see DobotAI's hand)
- Multi-stack support (different config per client vertical or platform)
- Audit pass (existing client systems checked and patched, not net-new)
- Phased rollout (critical integrations Day 1, secondary integrations Week 2)

## Build complexity notes
Tier 3 because every agency's stack and SOPs are different. Heavy upfront discovery, custom orchestration, and ongoing maintenance as the agency's offering evolves. Best deployed for agencies with 5+ clients/month onboarding cadence.
