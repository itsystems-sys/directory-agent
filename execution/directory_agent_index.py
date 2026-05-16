"""Parse every agent card in directory/ into a structured JSON index.

The index is the canonical machine-readable view of the directory used by
both Audit Mode and Maintain Mode. Run this before any audit or maintenance
action.

Usage:
    python3 execution/directory_agent_index.py
    python3 execution/directory_agent_index.py --print
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config import (  # noqa: E402
    DEPARTMENTS,
    DIRECTORY_ROOT,
    INDEX_FILE,
    STATE_DIR,
    STATUSES,
)


HEADER_RE = re.compile(r"^#\s+(.+?)\s*$")
FIELD_RE = re.compile(r"^\*\*(?P<field>[^*]+):\*\*\s*(?P<value>.+?)\s*$")
SAVINGS_RE = re.compile(
    r"\$(?P<low>[\d,]+)\s*[-]\s*\$?(?P<high>[\d,]+)",
)
HOURS_RE = re.compile(r"(?P<n>[\d.]+)\s*(?:-\s*[\d.]+\s*)?(?:hours?|hrs?)/week", re.I)
TIER_RE = re.compile(r"Tier\s*(?P<tier>[123])", re.I)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _parse_int(s: str) -> int:
    return int(s.replace(",", "").strip())


def _extract_section(body: str, header: str) -> str:
    """Return the text under a `## <header>` section, up to the next `##`."""
    pattern = rf"^##\s+{re.escape(header)}\s*$"
    lines = body.splitlines()
    out: list[str] = []
    capturing = False
    for line in lines:
        if re.match(pattern, line, re.I):
            capturing = True
            continue
        if capturing and line.startswith("## "):
            break
        if capturing:
            out.append(line)
    return "\n".join(out).strip()


def _bullets(section: str) -> list[str]:
    items: list[str] = []
    for line in section.splitlines():
        stripped = line.strip()
        if stripped.startswith("- ") or stripped.startswith("* "):
            items.append(stripped[2:].strip())
    return items


def parse_agent_card(path: Path) -> dict | None:
    """Return a structured dict for one agent card, or None if it isn't one."""
    if path.name in {"README.md", "_template.md"}:
        return None
    if not path.suffix == ".md":
        return None

    text = _read(path)
    lines = text.splitlines()
    if not lines:
        return None

    # Title is the first H1.
    name = None
    for line in lines:
        m = HEADER_RE.match(line)
        if m:
            name = m.group(1).strip()
            break
    if not name:
        return None

    # Front-matter style bold fields at the top.
    fields: dict[str, str] = {}
    for line in lines[:25]:
        m = FIELD_RE.match(line)
        if m:
            fields[m.group("field").strip().lower()] = m.group("value").strip()

    department = fields.get("department", "").lower().replace(" ", "-")
    if department not in DEPARTMENTS:
        # Try inferring from the parent folder.
        department = path.parent.name.lower()

    status = fields.get("status", "Roadmap")
    if status not in STATUSES:
        status = "Roadmap"

    tier_raw = fields.get("build complexity", "")
    tier_m = TIER_RE.search(tier_raw)
    tier = int(tier_m.group("tier")) if tier_m else None

    build_pack = fields.get("build pack", "TBD")
    featured = fields.get("featured client", "")
    featured_clients = [c.strip() for c in re.split(r"[,/]", featured) if c.strip() and c.lower() != "n/a"]

    impact_section = _extract_section(text, "Impact")
    savings_low = savings_high = None
    sav_m = SAVINGS_RE.search(impact_section)
    if sav_m:
        savings_low = _parse_int(sav_m.group("low"))
        savings_high = _parse_int(sav_m.group("high"))

    hours = None
    hr_m = HOURS_RE.search(impact_section)
    if hr_m:
        try:
            hours = float(hr_m.group("n"))
        except ValueError:
            hours = None

    when_needed = _bullets(_extract_section(text, "When the client needs this"))
    inputs = _bullets(_extract_section(text, "Inputs"))
    outputs = _bullets(_extract_section(text, "Outputs"))
    integrations_text = _extract_section(text, "Integrations")
    integrations: list[str] = []
    for line in integrations_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            integrations.extend(p.strip() for p in stripped[2:].split(",") if p.strip())
    variations = _bullets(_extract_section(text, "Common variations"))
    what_it_does = _extract_section(text, "What it does")

    return {
        "slug": path.stem,
        "name": name,
        "department": department,
        "status": status,
        "tier": tier,
        "build_pack": build_pack,
        "file": str(path.relative_to(DIRECTORY_ROOT.parent)).replace("\\", "/"),
        "featured_clients": featured_clients,
        "what_it_does": what_it_does,
        "when_needed": when_needed,
        "inputs": inputs,
        "outputs": outputs,
        "integrations": integrations,
        "variations": variations,
        "monthly_savings_low": savings_low,
        "monthly_savings_high": savings_high,
        "time_saved_hours_per_week": hours,
    }


def build_index() -> dict:
    agents: list[dict] = []
    for dept in DEPARTMENTS:
        dept_dir = DIRECTORY_ROOT / dept
        if not dept_dir.exists():
            continue
        for md in sorted(dept_dir.glob("*.md")):
            card = parse_agent_card(md)
            if card:
                agents.append(card)

    by_department: dict[str, int] = {d: 0 for d in DEPARTMENTS}
    by_status: dict[str, int] = {s: 0 for s in STATUSES}
    for a in agents:
        by_department[a["department"]] = by_department.get(a["department"], 0) + 1
        by_status[a["status"]] = by_status.get(a["status"], 0) + 1

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "agents": agents,
        "by_department": by_department,
        "by_status": by_status,
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--print", action="store_true", help="Print the index instead of just writing it")
    p.add_argument(
        "--sync-github",
        action="store_true",
        help="Also fetch repo + release state from GitHub and merge into the index",
    )
    args = p.parse_args()

    STATE_DIR.mkdir(parents=True, exist_ok=True)
    index = build_index()

    if args.sync_github:
        from github_sync import CredsError, enrich_index, fetch_github_state, load_creds
        try:
            owner, token = load_creds()
        except CredsError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 2
        gh_state = fetch_github_state(owner, token)
        index = enrich_index(index, gh_state, owner)

    INDEX_FILE.write_text(json.dumps(index, indent=2), encoding="utf-8")

    print(f"Indexed {len(index['agents'])} agents -> {INDEX_FILE}")
    print(f"  By status: {index['by_status']}")
    print(f"  By department: {index['by_department']}")
    if args.sync_github:
        print(f"  By GitHub status: {index['by_github_status']}")
        if index["orphan_repos"]:
            print(f"  Orphan repos (on GitHub, no directory card): {index['orphan_repos']}")

    if args.print:
        print(json.dumps(index, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
