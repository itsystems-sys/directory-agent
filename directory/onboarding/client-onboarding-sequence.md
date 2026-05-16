# Client Onboarding Sequence Agent

**Department:** Onboarding
**Status:** Roadmap
**Build Complexity:** Tier 1 (template deploy)
**Build Pack:** TBD
**Featured Client:** Social Scout

## What it does
Fires a multi-step onboarding sequence the moment a deal closes: welcome email, intake form, access requests, kickoff scheduling, document collection, and Day 1 / 3 / 7 check-ins. Replaces the manual onboarding email template marathon.

## When the client needs this
- Account managers manually write welcome emails per client
- Intake forms get sent late or not at all
- Clients sit in limbo between contract signed and kickoff
- Onboarding quality depends on which AM caught it
- Founder is asked "did the new client get onboarded?" weekly

## Inputs
- Deal closed-won trigger in CRM
- Client contact info, plan tier, AM assignment from CRM
- Plan-specific onboarding templates

## Outputs
- Welcome email sent within minutes of close
- Intake form delivered with personalized fields
- Calendly link for kickoff scheduling
- Slack channel created and pre-loaded with client brief
- Day 1, 3, 7 nudge sequences scheduled
- Onboarding completion checklist tracked in CRM

## Integrations
- CRM (Close, HubSpot, GHL)
- Email (Gmail, Outlook, Postmark for transactional)
- Calendly, Cal.com
- Slack
- Notion or Google Docs for client briefs

## Impact
**Monthly savings:** $1,500-2,500 (assumes 4-10 new clients/month, 2-3 hrs each)
**Time saved:** 10-15 hours/week at peak onboarding volume
**Other gains:** Consistent first impression, kickoff scheduled within 24-48 hrs of close, no client falls through the cracks

## Common variations
- Plan-tier branching (Starter onboarding vs VIP onboarding)
- Vertical-specific intake forms (ecom client vs SaaS client)
- Multi-stakeholder onboarding (CMO + ops lead get parallel sequences)
- Hand-off to [[client-fulfillment-integration]] for tech buildout

## Build complexity notes
Tier 1 because the sequence pattern is standardized. Customization is content (emails, briefs, intake form fields) and which tools the client uses for each stage.
