# Directive: Directory Agent - Audit Mode

**Owned by:** Directory Agent (this folder's root)
**Trigger phrases:** "department map audit", "match [prospect] to our directory", "what agents would [prospect] need"
**Output:** `.tmp/department_map_<prospect_slug>_<YYYY-MM-DD>.md` -> (optional) Google Doc -> (optional) Slack

---

## Purpose

Match a prospect's manual processes and pain points to agents in the DobotAI directory, quantify the monthly savings, and produce a client-ready Department Map audit deliverable.

This is the sales engine for the fractional AI engineer offering. Every discovery call should be able to feed into this audit.

---

## Prerequisites

- `../directory/` is populated with current agent cards
- `state/directory_index.json` is fresh (or re-run the indexer first)
- Prospect context exists in one of:
  - Free-text pain points passed via `--pains`
  - A discovery call transcript at `--transcript <path>`
  - A client profile path provided by the orchestrator (e.g. `<orchestrator>/clients/<slug>/profile.md`)

---

## Inputs (required)

| Input | Source | Notes |
|-------|--------|-------|
| Prospect name | CLI flag | Used for slug + doc title |
| Niche / industry | CLI flag or profile | Drives matching heuristics |
| Pain points | CLI flag, transcript, or profile | Free text, one per line if list |

## Inputs (optional - scale savings if available)

| Input | Effect |
|-------|--------|
| Lead volume (per week or month) | Scales lead-related agent savings |
| Team size | Scales reporting / handoff agent savings |
| Tech stack | Confirms integration fit (e.g. "they're on HubSpot, agent supports it") |
| Current automation level (0-100%) | Sets the realistic upper bound of savings |

---

## Process

### Step 1: Refresh the index
```bash
python3 execution/directory_agent_index.py
```

This parses every `directory/**/*.md` agent card into `state/directory_index.json`. Never run the audit on a stale index.

### Step 2: Load context
Required:
```
../directory/README.md           -> current state of the directory
state/directory_index.json       -> structured agent index
```

Optional (if orchestrator provides them):
```
<orchestrator>/context/agency.md        -> brand voice for audit tone
<orchestrator>/context/services.md      -> tier definitions, case studies
<orchestrator>/clients/<slug>/profile.md   -> existing-client context
<orchestrator>/skills/SKILL_BIBLE_<niche>.md   -> niche expertise
```

### Step 3: Run the audit script
```bash
python3 execution/directory_agent_audit.py \
  --prospect "Augmentum" \
  --niche "influencer marketing agency" \
  --pains "manual reporting, weak client dashboards, slow lead opt-in collection" \
  --lead-volume 1000 \
  --team-size 23
```

The script will:
1. Load the index
2. For each pain point, semantic-match against the agent cards' "When the client needs this" section
3. Scale `monthly_savings_low/high` using volume signals when applicable
4. Group matches by department
5. Sum totals and pick the retainer tier from `RETAINER_THRESHOLDS`
6. Render the markdown doc

### Step 4: Quality gate the output
Before delivery, verify:
- [ ] Every pain point is either matched to an agent OR explicitly listed as "roadmap candidate"
- [ ] Each savings figure has its scaling assumption stated
- [ ] No agents in "Roadmap" status are counted in the savings total
- [ ] The recommended retainer tier matches the total savings range
- [ ] Top 3 quick wins are Tier 1 or Tier 2 (not Tier 3 - those are the upsell)
- [ ] No fabricated client names, results, or integrations
- [ ] No em dashes

### Step 5: Deliver (optional, requires orchestrator scripts)
The Directory Agent writes markdown to `.tmp/`. If an orchestrator provides delivery scripts, hand off:
```bash
# Example - orchestrator-side commands, not part of this agent
python3 <orchestrator>/execution/create_google_doc.py \
  --file "directory_agent/.tmp/department_map_<slug>_<date>.md" \
  --title "DobotAI Department Map Audit - <Prospect> - <Date>"

python3 <orchestrator>/execution/send_slack_notification.py \
  --message "Department Map audit ready for <Prospect>: <doc_url>"
```

### Step 6: Log the run
The audit script appends to `state/audit_history.json` automatically. Verify the entry has the matched agents, savings range, and doc URL.

---

## Output Structure

```markdown
# Department Map Audit - <Prospect>
**Date:** <YYYY-MM-DD> | **Niche:** <niche> | **Prepared by:** DobotAI

## Snapshot
- Team size, lead volume, current automation level, tech stack

## Pain Points -> Matched Agents
| Pain point | Matched agent | Department | Tier | Monthly savings (assumption) |
|---|---|---|---|---|

## Department-by-Department Summary
### Marketing
- Agents: ...
- Subtotal: $X - $Y/mo

### Sales
...

## Roadmap Candidates (pains we'd cover but haven't built yet)
- ...

## Bottom Line
- **Total estimated monthly savings:** $X - $Y
- **Recommended retainer tier:** Starter / Growth / Partnership
- **Top 3 quick wins (ship first):** ...
- **Build complexity:** N x Tier 1, M x Tier 2, K x Tier 3

## Next Steps
- Free audit -> proposal -> first agent ships in <timeline>
```

---

## Self-Annealing

After every audit:
- If a pain point couldn't be matched, add it to `directory/README.md` "Roadmap Priorities" as a candidate
- If the same scaling assumption keeps coming up, add it to the agent card's Impact section
- If a niche keeps showing up without a matching skill bible, flag for a new skill bible
