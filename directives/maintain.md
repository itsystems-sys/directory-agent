# Directive: Directory Agent - Maintain Mode

**Owned by:** Directory Agent (this folder's root)
**Trigger phrases:** "add [agent] to the directory", "mark [agent] as Built", "ingest the build pack", "refresh the directory README"
**Output:** updated `../directory/**/*.md` files + regenerated `../directory/README.md` + state log entries

---

## Purpose

Keep the `directory/` catalog in sync with what's actually shipped. The directory is the spine of the sales offering, the specialist's build queue, and the content engine. If it lies, the audit lies.

---

## Sub-Commands

### `add` - new agent card
Create a new agent entry from scratch or from a Build Pack.

```bash
python3 execution/directory_agent_maintain.py add \
  --name "Ad Copy Generation Agent" \
  --department marketing \
  --tier 2 \
  --status "Roadmap" \
  --from-build-pack "build_packs/2026-05-20_ad-copy/"   # optional
```

Behavior:
1. Slug the name (`ad-copy-generation-agent`)
2. Verify the slug doesn't already exist in the index (block on dup)
3. Copy `directory/_template.md` into `directory/<department>/<slug>.md`
4. If `--from-build-pack` provided, extract sections from `README.md` and `integration_guide.md` to pre-fill the card
5. Append the new agent to `directory/README.md` under its department
6. Re-run the indexer
7. Log to `state/maintenance_log.json`

### `status` - change agent status
```bash
python3 execution/directory_agent_maintain.py status \
  --slug ad-copy-generation-agent \
  --status Built \
  --build-pack "build_packs/2026-05-20_ad-copy/"   # required when flipping to Built
```

Behavior:
1. Locate the agent file via the index
2. Update the `**Status:**` line
3. If status is "Built" and `--build-pack` is given, update the `**Build Pack:**` line
4. Re-run the indexer
5. Log to `state/maintenance_log.json`

### `refresh-readme` - rebuild the directory README sections
```bash
python3 execution/directory_agent_maintain.py refresh-readme
```

Behavior:
1. Re-run the indexer to get a fresh snapshot
2. Rewrite the `## Agents by Department` section grouped by department, with link, tier, status, one-line description
3. Rewrite the `## v1 Stats` section: agent count, departments covered, savings range
4. Preserve all other README sections verbatim
5. Log to `state/maintenance_log.json`

### `gaps` - report what's missing
```bash
python3 execution/directory_agent_maintain.py gaps
```

Behavior:
- Lists departments with fewer than 2 Built agents
- Lists Roadmap agents that have appeared in 2+ recent audits (high pull demand)
- Lists Built agents missing a Build Pack link
- Prints to stdout, no file changes

---

## Quality Gates

### For `add`
- [ ] Department is one of the canonical six
- [ ] Tier is 1, 2, or 3
- [ ] Status is Built, In Build, or Roadmap
- [ ] Slug is unique (no overwrite without explicit `--force`)
- [ ] If status is Built, a Build Pack path is provided
- [ ] All template sections are present in the resulting file (template copy, not partial)

### For `status`
- [ ] Slug exists in the index
- [ ] New status is one of the three valid values
- [ ] Flipping to "Built" requires a Build Pack path
- [ ] Old status logged for audit trail

### For `refresh-readme`
- [ ] Other README sections (How to use, Complexity Tiers, Adding a new agent, Status legend, Roadmap Priorities) are preserved verbatim
- [ ] Agent count in v1 Stats matches the index count
- [ ] No agents missing from the by-department list

---

## Hard Rules

1. **Never delete an agent card via Maintain Mode.** Deletion requires explicit user confirmation through a separate manual step.
2. **Never edit the `## How to use this directory` or `## Complexity Tiers` sections of the README** via the script. Those are hand-curated.
3. **Status changes are one-way unless the user explicitly reverts.** Built -> In Build is allowed but logged with a reason.
4. **Build Pack links must be paths or URLs that exist** at the time of the status change.
5. **Index is always refreshed at the end of any mutation** so subsequent runs see the change.
6. **No em dashes** in any new card content.

---

## Self-Annealing

After every maintenance run:
- If `gaps` flags a Roadmap agent appearing in 2+ recent audits, surface it to Doby as the next build priority
- If a new department appears (rare), update `config.py` `DEPARTMENTS` and `DEPARTMENT_LABELS`
- If the template gets a new section, retrofit existing cards (one-time migration script, not part of routine maintenance)
