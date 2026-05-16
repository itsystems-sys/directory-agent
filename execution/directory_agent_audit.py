"""Department Map Audit - match a prospect's pain points to directory agents.

Reads the JSON index produced by directory_agent_index.py, scores each agent
against the prospect's stated pains, scales savings using volume signals,
and renders a client-ready markdown audit.

Usage:
    python3 execution/directory_agent_audit.py \
        --prospect "Augmentum" \
        --niche "influencer marketing agency" \
        --pains "manual reporting, weak client dashboards, slow opt-in collection" \
        --lead-volume 1000 \
        --team-size 23

    # Or read pains from a transcript file:
    python3 execution/directory_agent_audit.py \
        --prospect "Augmentum" \
        --niche "influencer marketing agency" \
        --transcript ".tmp/augmentum_discovery_call.md"
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config import (  # noqa: E402
    AUDIT_HISTORY_FILE,
    DEPARTMENT_LABELS,
    INDEX_FILE,
    RETAINER_THRESHOLDS,
    STATE_DIR,
    TMP_DIR,
    slugify,
)


STOPWORDS = {
    "the", "a", "an", "is", "are", "to", "of", "for", "and", "or", "in", "on",
    "at", "with", "by", "we", "our", "their", "they", "it", "this", "that",
    "be", "have", "has", "do", "does", "from", "as", "so", "too", "no",
    "not", "but", "if", "when", "where", "what", "how", "who",
}


def _tokens(text: str) -> set[str]:
    return {
        t.lower()
        for t in re.findall(r"[A-Za-z][A-Za-z0-9_-]+", text or "")
        if len(t) > 2 and t.lower() not in STOPWORDS
    }


def split_pains(raw: str) -> list[str]:
    """Split a free-text pain list into individual pain strings."""
    if not raw:
        return []
    # Split on newline OR comma OR semicolon, but not on commas inside parens.
    parts = re.split(r"[\n;]+|,(?![^()]*\))", raw)
    return [p.strip().strip("-* ") for p in parts if p.strip()]


def score_agent_against_pain(pain: str, agent: dict) -> float:
    """Return a 0-1 score for how well an agent matches a pain string."""
    pain_tokens = _tokens(pain)
    if not pain_tokens:
        return 0.0

    pool = " ".join(
        [
            agent.get("what_it_does", ""),
            " ".join(agent.get("when_needed", [])),
            " ".join(agent.get("variations", [])),
            agent.get("name", ""),
        ]
    )
    agent_tokens = _tokens(pool)
    if not agent_tokens:
        return 0.0

    overlap = pain_tokens & agent_tokens
    if not overlap:
        return 0.0
    return len(overlap) / len(pain_tokens)


def scale_savings(agent: dict, lead_volume: int | None, team_size: int | None) -> tuple[int, int]:
    """Apply a simple multiplier based on volume signals.

    Bounded so we never balloon savings to fantasy land.
    """
    low = agent.get("monthly_savings_low") or 0
    high = agent.get("monthly_savings_high") or 0
    if low == 0 and high == 0:
        return 0, 0

    multiplier = 1.0
    name = (agent.get("name") or "").lower()
    pool = " ".join(agent.get("when_needed", [])).lower()

    if lead_volume:
        if "lead" in name or "lead" in pool or "router" in name:
            # Baseline assumption ~200 leads/week. Scale linearly, cap at 3x.
            multiplier *= min(3.0, max(0.5, lead_volume / 200))

    if team_size:
        if any(k in pool for k in ["report", "dashboard", "handoff", "summary"]):
            multiplier *= min(2.5, max(0.6, team_size / 10))

    return int(low * multiplier), int(high * multiplier)


def pick_retainer(total_low: int, total_high: int) -> str:
    midpoint = (total_low + total_high) / 2
    for tier, (lo, hi) in RETAINER_THRESHOLDS.items():
        if midpoint >= lo and (hi is None or midpoint < hi):
            return tier
    return "Starter"


def match_pains(pains: list[str], agents: list[dict], threshold: float = 0.2) -> list[dict]:
    """For each pain, return the best-scoring agent(s) above threshold."""
    out = []
    for pain in pains:
        scored = []
        for agent in agents:
            score = score_agent_against_pain(pain, agent)
            if score >= threshold:
                scored.append((score, agent))
        scored.sort(key=lambda x: x[0], reverse=True)
        if scored:
            best = scored[0][1]
            out.append({"pain": pain, "agent": best, "score": scored[0][0]})
        else:
            out.append({"pain": pain, "agent": None, "score": 0})
    return out


def render_audit(
    prospect: str,
    niche: str,
    pains: list[str],
    matches: list[dict],
    lead_volume: int | None,
    team_size: int | None,
    tech_stack: str | None,
) -> tuple[str, dict]:
    today = date.today().isoformat()

    dept_groups: dict[str, list[dict]] = {}
    roadmap_pains: list[str] = []
    total_low = total_high = 0
    quick_wins: list[dict] = []
    used_slugs: set[str] = set()

    for m in matches:
        agent = m["agent"]
        if not agent:
            roadmap_pains.append(m["pain"])
            continue
        if agent["status"] != "Built":
            # Don't add Roadmap or In Build agents to savings, but still surface them.
            roadmap_pains.append(f"{m['pain']} -> candidate: {agent['name']} ({agent['status']})")
            continue
        if agent["slug"] in used_slugs:
            continue
        used_slugs.add(agent["slug"])

        low, high = scale_savings(agent, lead_volume, team_size)
        total_low += low
        total_high += high

        dept = agent["department"]
        dept_groups.setdefault(dept, []).append({**agent, "_low": low, "_high": high, "_pain": m["pain"]})

        if agent.get("tier") in (1, 2):
            quick_wins.append(agent)

    quick_wins = quick_wins[:3]

    retainer = pick_retainer(total_low, total_high)

    lines: list[str] = []
    lines.append(f"# Department Map Audit - {prospect}")
    lines.append(f"**Date:** {today} | **Niche:** {niche} | **Prepared by:** DobotAI")
    lines.append("")
    lines.append("## Snapshot")
    snap = []
    if team_size:
        snap.append(f"- Team size: {team_size}")
    if lead_volume:
        snap.append(f"- Lead volume: ~{lead_volume}/week")
    if tech_stack:
        snap.append(f"- Tech stack: {tech_stack}")
    if not snap:
        snap.append("- No volume signals provided. Savings reflect baseline assumptions from each agent card.")
    lines.extend(snap)
    lines.append("")

    lines.append("## Pain Points -> Matched Agents")
    lines.append("")
    lines.append("| Pain point | Matched agent | Department | Tier | Monthly savings |")
    lines.append("|---|---|---|---|---|")
    for m in matches:
        agent = m["agent"]
        if not agent:
            lines.append(f"| {m['pain']} | (no match - roadmap candidate) | - | - | - |")
            continue
        if agent["status"] != "Built":
            lines.append(
                f"| {m['pain']} | {agent['name']} ({agent['status']}) | {DEPARTMENT_LABELS.get(agent['department'], agent['department'])} | T{agent.get('tier') or '?'} | (not in total - not yet built) |"
            )
            continue
        low, high = scale_savings(agent, lead_volume, team_size)
        lines.append(
            f"| {m['pain']} | {agent['name']} | {DEPARTMENT_LABELS.get(agent['department'], agent['department'])} | T{agent.get('tier') or '?'} | ${low:,} - ${high:,} |"
        )
    lines.append("")

    lines.append("## Department-by-Department Summary")
    lines.append("")
    for dept, items in dept_groups.items():
        sub_low = sum(i["_low"] for i in items)
        sub_high = sum(i["_high"] for i in items)
        lines.append(f"### {DEPARTMENT_LABELS.get(dept, dept)}")
        for i in items:
            lines.append(f"- **{i['name']}** (T{i.get('tier') or '?'}) - ${i['_low']:,} - ${i['_high']:,}/mo")
        lines.append(f"- **Subtotal:** ${sub_low:,} - ${sub_high:,}/mo")
        lines.append("")

    if roadmap_pains:
        lines.append("## Roadmap Candidates (pains we'd cover, not yet built)")
        for p in roadmap_pains:
            lines.append(f"- {p}")
        lines.append("")

    lines.append("## Bottom Line")
    lines.append(f"- **Total estimated monthly savings:** ${total_low:,} - ${total_high:,}")
    lines.append(f"- **Recommended retainer tier:** {retainer}")
    if quick_wins:
        names = ", ".join(a["name"] for a in quick_wins)
        lines.append(f"- **Top quick wins (ship first):** {names}")
    lines.append("")

    lines.append("## Next Steps")
    lines.append("- Confirm scope and tier in a 30-min follow-up")
    lines.append("- Ship the first quick-win agent within 1 week of kickoff")
    lines.append("- Roll the rest into the retainer cadence")

    body = "\n".join(lines)

    history_entry = {
        "prospect": prospect,
        "date": today,
        "niche": niche,
        "matched_agents": sorted(used_slugs),
        "monthly_savings_low": total_low,
        "monthly_savings_high": total_high,
        "recommended_tier": retainer,
        "roadmap_candidates": roadmap_pains,
    }
    return body, history_entry


def append_history(entry: dict) -> None:
    AUDIT_HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    if AUDIT_HISTORY_FILE.exists():
        data = json.loads(AUDIT_HISTORY_FILE.read_text(encoding="utf-8"))
    else:
        data = {"audits": []}
    data["audits"].append(entry)
    AUDIT_HISTORY_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--prospect", required=True)
    p.add_argument("--niche", required=True)
    p.add_argument("--pains", help="Comma- or newline-separated list of pain points")
    p.add_argument("--transcript", help="Path to a transcript file. Lines starting with '- pain:' are extracted.")
    p.add_argument("--lead-volume", type=int, help="Leads per week, used to scale savings")
    p.add_argument("--team-size", type=int)
    p.add_argument("--tech-stack", help="Free-text tech stack note for the snapshot")
    p.add_argument("--output", help="Override output path. Default: .tmp/department_map_<slug>_<date>.md")
    args = p.parse_args()

    if not INDEX_FILE.exists():
        print("Index missing. Run: python3 execution/directory_agent_index.py", file=sys.stderr)
        return 2
    index = json.loads(INDEX_FILE.read_text(encoding="utf-8"))
    agents = index.get("agents", [])
    if not agents:
        print("Index is empty. No agents to match against.", file=sys.stderr)
        return 2

    pains_raw = args.pains or ""
    if args.transcript:
        tpath = Path(args.transcript)
        if tpath.exists():
            pains_raw += "\n" + tpath.read_text(encoding="utf-8")
    pains = split_pains(pains_raw)
    if not pains:
        print("No pain points provided. Pass --pains or --transcript.", file=sys.stderr)
        return 2

    matches = match_pains(pains, agents)
    body, history_entry = render_audit(
        args.prospect, args.niche, pains, matches,
        args.lead_volume, args.team_size, args.tech_stack,
    )

    TMP_DIR.mkdir(parents=True, exist_ok=True)
    out_path = Path(args.output) if args.output else TMP_DIR / f"department_map_{slugify(args.prospect)}_{date.today().isoformat()}.md"
    out_path.write_text(body, encoding="utf-8")

    append_history({**history_entry, "output_file": str(out_path)})

    print(f"Audit written: {out_path}")
    print(f"  Matched agents: {len(history_entry['matched_agents'])}")
    print(f"  Savings: ${history_entry['monthly_savings_low']:,} - ${history_entry['monthly_savings_high']:,}/mo")
    print(f"  Recommended tier: {history_entry['recommended_tier']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
