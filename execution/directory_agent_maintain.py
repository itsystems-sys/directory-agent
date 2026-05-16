"""Directory Agent - Maintain Mode.

Sub-commands:
  add             Create a new agent card from the template (optionally seeded from a Build Pack)
  status          Update an agent's status (Built / In Build / Roadmap)
  refresh-readme  Rebuild the by-department list and v1 stats in directory/README.md
  gaps            Print coverage gaps (departments, missing build packs, high-demand roadmap items)

Usage examples:
    python3 execution/directory_agent_maintain.py add \
        --name "Ad Copy Generation Agent" \
        --department marketing --tier 2 --status Roadmap

    python3 execution/directory_agent_maintain.py status \
        --slug ad-copy-generation-agent --status Built \
        --build-pack "build_packs/2026-05-20_ad-copy/"

    python3 execution/directory_agent_maintain.py refresh-readme
    python3 execution/directory_agent_maintain.py gaps
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config import (  # noqa: E402
    AUDIT_HISTORY_FILE,
    DEPARTMENT_LABELS,
    DEPARTMENTS,
    DIRECTORY_README,
    DIRECTORY_ROOT,
    DIRECTORY_TEMPLATE,
    INDEX_FILE,
    MAINTENANCE_LOG_FILE,
    STATUSES,
    TIERS,
    slugify,
)


def _run_indexer() -> None:
    """Refresh state/directory_index.json by invoking the indexer."""
    indexer = Path(__file__).parent / "directory_agent_index.py"
    subprocess.run([sys.executable, str(indexer)], check=True)


def _load_index() -> dict:
    if not INDEX_FILE.exists():
        _run_indexer()
    return json.loads(INDEX_FILE.read_text(encoding="utf-8"))


def _log_event(event: dict) -> None:
    MAINTENANCE_LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    if MAINTENANCE_LOG_FILE.exists():
        data = json.loads(MAINTENANCE_LOG_FILE.read_text(encoding="utf-8"))
    else:
        data = {"events": []}
    data["events"].append({**event, "date": date.today().isoformat()})
    MAINTENANCE_LOG_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


# ---------- add ----------

def cmd_add(args: argparse.Namespace) -> int:
    if args.department not in DEPARTMENTS:
        print(f"Invalid department '{args.department}'. Valid: {DEPARTMENTS}", file=sys.stderr)
        return 2
    if args.tier not in TIERS:
        print(f"Invalid tier {args.tier}. Valid: {list(TIERS)}", file=sys.stderr)
        return 2
    if args.status not in STATUSES:
        print(f"Invalid status '{args.status}'. Valid: {STATUSES}", file=sys.stderr)
        return 2
    if args.status == "Built" and not args.build_pack:
        print("Status=Built requires --build-pack path", file=sys.stderr)
        return 2

    slug = slugify(args.name)
    target = DIRECTORY_ROOT / args.department / f"{slug}.md"

    index = _load_index()
    existing = {a["slug"] for a in index.get("agents", [])}
    if slug in existing and not args.force:
        print(f"Agent '{slug}' already exists. Use --force to overwrite.", file=sys.stderr)
        return 2

    template = DIRECTORY_TEMPLATE.read_text(encoding="utf-8")
    body = template.replace("[Agent Name]", args.name)
    body = re.sub(
        r"\*\*Department:\*\* \[.*?\]",
        f"**Department:** {DEPARTMENT_LABELS[args.department]}",
        body, count=1,
    )
    body = re.sub(
        r"\*\*Status:\*\* Built / In Build / Roadmap",
        f"**Status:** {args.status}",
        body, count=1,
    )
    body = re.sub(
        r"\*\*Build Complexity:\*\* .*",
        f"**Build Complexity:** {TIERS[args.tier]['label']}",
        body, count=1,
    )
    if args.build_pack:
        body = re.sub(
            r"\*\*Build Pack:\*\* \[path or \"TBD\"\]",
            f"**Build Pack:** {args.build_pack}",
            body, count=1,
        )

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(body, encoding="utf-8")

    _run_indexer()
    _log_event({"action": "add", "slug": slug, "department": args.department, "status": args.status})
    cmd_refresh_readme(argparse.Namespace())

    print(f"Added agent card: {target}")
    return 0


# ---------- status ----------

def cmd_status(args: argparse.Namespace) -> int:
    if args.status not in STATUSES:
        print(f"Invalid status '{args.status}'. Valid: {STATUSES}", file=sys.stderr)
        return 2
    if args.status == "Built" and not args.build_pack:
        print("Status=Built requires --build-pack path", file=sys.stderr)
        return 2

    index = _load_index()
    agent = next((a for a in index["agents"] if a["slug"] == args.slug), None)
    if not agent:
        print(f"Slug '{args.slug}' not found.", file=sys.stderr)
        return 2

    fpath = Path(agent["file"])
    if not fpath.is_absolute():
        fpath = DIRECTORY_ROOT.parent / fpath
    text = fpath.read_text(encoding="utf-8")
    old_status = agent["status"]

    new_text = re.sub(
        r"^\*\*Status:\*\*.*$",
        f"**Status:** {args.status}",
        text, count=1, flags=re.MULTILINE,
    )
    if args.build_pack:
        new_text = re.sub(
            r"^\*\*Build Pack:\*\*.*$",
            f"**Build Pack:** {args.build_pack}",
            new_text, count=1, flags=re.MULTILINE,
        )
    fpath.write_text(new_text, encoding="utf-8")

    _run_indexer()
    _log_event({"action": "status_update", "slug": args.slug, "from": old_status, "to": args.status})
    cmd_refresh_readme(argparse.Namespace())

    print(f"Status updated: {args.slug} {old_status} -> {args.status}")
    return 0


# ---------- refresh-readme ----------

DEPT_SECTION_RE = re.compile(
    r"(## Agents by Department\s*\n)(.*?)(?=\n## )",
    re.S,
)
STATS_SECTION_RE = re.compile(
    r"(## v1 Stats\s*\n)(.*?)(?=\n## )",
    re.S,
)


def _short_desc(agent: dict) -> str:
    """A one-line agent description for the README."""
    tier = agent.get("tier")
    status = agent.get("status")
    what = (agent.get("what_it_does") or "").split(".")[0].strip()
    tier_str = f"Tier {tier}, " if tier else ""
    return f"{tier_str}{status}. {what}".rstrip(".") + "."


def cmd_refresh_readme(args: argparse.Namespace) -> int:
    index = _load_index()
    agents = index.get("agents", [])

    by_dept: dict[str, list[dict]] = {d: [] for d in DEPARTMENTS}
    for a in agents:
        by_dept.setdefault(a["department"], []).append(a)

    lines = []
    for dept in DEPARTMENTS:
        label = DEPARTMENT_LABELS[dept]
        lines.append(f"\n### {label}")
        items = sorted(by_dept.get(dept, []), key=lambda a: (a.get("tier") or 99, a["name"]))
        if not items:
            lines.append("- *(no agents catalogued yet)*")
            continue
        for a in items:
            rel = a["file"]
            if rel.startswith("directory/"):
                rel = rel[len("directory/"):]
            lines.append(f"- [{a['name']}]({rel}) - {_short_desc(a)}")
    new_dept_block = "\n".join(lines).strip() + "\n"

    built_count = sum(1 for a in agents if a["status"] == "Built")
    depts_covered = sum(1 for d in DEPARTMENTS if by_dept.get(d))
    low_sum = sum(a.get("monthly_savings_low") or 0 for a in agents if a["status"] == "Built")
    high_sum = sum(a.get("monthly_savings_high") or 0 for a in agents if a["status"] == "Built")

    stats_block = (
        f"\n- {len(agents)} agents catalogued ({built_count} Built)\n"
        f"- {depts_covered} of {len(DEPARTMENTS)} departments covered\n"
        f"- Combined monthly savings range, full deployment per client: **${low_sum:,} - ${high_sum:,}**\n"
        f"- Target by Month 3: 20+ agents catalogued, every entry with a published Build Pack\n"
    )

    text = DIRECTORY_README.read_text(encoding="utf-8")
    text = DEPT_SECTION_RE.sub(lambda m: m.group(1) + new_dept_block, text)
    text = STATS_SECTION_RE.sub(lambda m: m.group(1) + stats_block, text)
    DIRECTORY_README.write_text(text, encoding="utf-8")

    _log_event({"action": "refresh_readme", "agents": len(agents), "built": built_count})
    print(f"README refreshed. {len(agents)} agents ({built_count} Built).")
    return 0


# ---------- gaps ----------

def cmd_gaps(args: argparse.Namespace) -> int:
    index = _load_index()
    agents = index.get("agents", [])

    by_dept: dict[str, list[dict]] = {d: [] for d in DEPARTMENTS}
    for a in agents:
        by_dept.setdefault(a["department"], []).append(a)

    print("== Department coverage ==")
    for d in DEPARTMENTS:
        built = [a for a in by_dept[d] if a["status"] == "Built"]
        flag = "  LOW" if len(built) < 2 else ""
        print(f"  {DEPARTMENT_LABELS[d]:<15} Built={len(built)} Total={len(by_dept[d])}{flag}")

    print("\n== Built agents missing a Build Pack ==")
    missing = [a for a in agents if a["status"] == "Built" and (not a.get("build_pack") or a["build_pack"] == "TBD")]
    for a in missing:
        print(f"  - {a['slug']}")
    if not missing:
        print("  (none)")

    print("\n== Roadmap agents appearing in recent audits ==")
    if AUDIT_HISTORY_FILE.exists():
        history = json.loads(AUDIT_HISTORY_FILE.read_text(encoding="utf-8")).get("audits", [])
        pull: dict[str, int] = {}
        for h in history[-20:]:
            for s in h.get("roadmap_candidates", []):
                pull[s] = pull.get(s, 0) + 1
        if pull:
            for k, v in sorted(pull.items(), key=lambda x: x[1], reverse=True):
                print(f"  {v}x - {k}")
        else:
            print("  (no audit history yet)")
    else:
        print("  (no audit history yet)")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    pa = sub.add_parser("add", help="Add a new agent card")
    pa.add_argument("--name", required=True)
    pa.add_argument("--department", required=True, choices=DEPARTMENTS)
    pa.add_argument("--tier", required=True, type=int, choices=[1, 2, 3])
    pa.add_argument("--status", default="Roadmap", choices=STATUSES)
    pa.add_argument("--build-pack", help="Build Pack path or URL (required if status is Built)")
    pa.add_argument("--force", action="store_true")
    pa.set_defaults(func=cmd_add)

    ps = sub.add_parser("status", help="Change an agent's status")
    ps.add_argument("--slug", required=True)
    ps.add_argument("--status", required=True, choices=STATUSES)
    ps.add_argument("--build-pack")
    ps.set_defaults(func=cmd_status)

    pr = sub.add_parser("refresh-readme", help="Rebuild the directory README sections")
    pr.set_defaults(func=cmd_refresh_readme)

    pg = sub.add_parser("gaps", help="Print coverage gaps")
    pg.set_defaults(func=cmd_gaps)

    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
