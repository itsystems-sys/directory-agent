# CRM Migration & Cleanup Agent

**Department:** Internal Ops
**Status:** Roadmap
**Build Complexity:** Tier 3 (custom build)
**Build Pack:** TBD
**Featured Client:** Sell More Online (Evan), Social Scout

## What it does
Migrates lead and deal data between CRM platforms, cleans existing data (deduplication, normalization, tag remapping), and rebuilds the pipeline structure (columns, statuses, automations) so the team can actually use the CRM post-migration.

## When the client needs this
- A CRM migration attempt failed and data is corrupted
- Leads import as strings of numbers, tags missing, pipelines unusable
- Existing CRM is messy and managers can't trust it
- Multiple hires tried to fix it and couldn't
- Sales team has stopped using the CRM because it's unreliable

## Inputs
- Source CRM export or live API access
- Target CRM credentials and admin access
- Pipeline structure spec (columns, statuses, custom fields)
- Tag mapping and cleanup rules
- Sample of "good" records to use as a target template

## Outputs
- Clean data imported into target CRM
- Pipeline structure rebuilt and tested
- Standard automations deployed (lead capture, status changes, routing)
- Validation report showing migration accuracy and what was dropped or merged
- Rollback plan documented

## Integrations
- Source and target CRMs (Close, HubSpot, Pipedrive, GHL, Salesforce)
- LLM (for data cleanup, deduplication, normalization)
- Standard automation library

## Impact
**Monthly savings:** $4,000-8,000 in productivity recovery once CRM is usable; one-time engineering cost replaced
**Time saved:** Sales team gets back full pipeline visibility and stops working around the CRM
**Other gains:** Sales team can actually trust the CRM, accurate forecasting, no more migration debt accumulating

## Common variations
- Multi-source consolidation (merging 2+ CRMs into one)
- Vertical-specific structure (agency, SaaS, ecom)
- Phased migration with parallel running for risk reduction
- Audit-only mode (no migration, just cleanup of existing CRM)

## Build complexity notes
Tier 3 because every migration is bespoke. Heavy discovery on data quality, custom field mapping, automation rebuild. Often paired post-migration with [[lead-capture-agent]] and [[lead-status-auto-update]] so the cleaned CRM doesn't re-degrade.
