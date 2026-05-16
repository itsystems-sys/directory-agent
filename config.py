"""Directory Agent configuration.

Canonical constants for the directory_agent sub-agent. Imported by every
execution script so paths, departments, and tier definitions stay in sync.
"""

from pathlib import Path

# This file lives at <Agents root>/directory_agent/config.py
AGENT_ROOT = Path(__file__).resolve().parent
AGENTS_ROOT = AGENT_ROOT.parent

# The catalog of agent cards lives inside this agent's folder so the directory
# agent is self-contained. (Previously documented as `../directory/` but the
# nested layout has been the actual structure since the catalog was created.)
DIRECTORY_ROOT = AGENT_ROOT / "directory"
DIRECTORY_README = DIRECTORY_ROOT / "README.md"
DIRECTORY_TEMPLATE = DIRECTORY_ROOT / "_template.md"

STATE_DIR = AGENT_ROOT / "state"
INDEX_FILE = STATE_DIR / "directory_index.json"
AUDIT_HISTORY_FILE = STATE_DIR / "audit_history.json"
MAINTENANCE_LOG_FILE = STATE_DIR / "maintenance_log.json"

TMP_DIR = AGENT_ROOT / ".tmp"

DEPARTMENTS = [
    "marketing",
    "sales",
    "onboarding",
    "fulfillment",
    "retention",
    "internal-ops",
]

DEPARTMENT_LABELS = {
    "marketing": "Marketing",
    "sales": "Sales",
    "onboarding": "Onboarding",
    "fulfillment": "Fulfillment",
    "retention": "Retention",
    "internal-ops": "Internal Ops",
}

STATUSES = ["Built", "In Build", "Roadmap"]

TIERS = {
    1: {
        "label": "Tier 1 (template deploy)",
        "build_time": "Under 1 week",
        "customization": "Field mapping, content",
        "retainer": "Starter",
    },
    2: {
        "label": "Tier 2 (light customization)",
        "build_time": "1-2 weeks",
        "customization": "Integration + prompt tuning + business rules",
        "retainer": "Growth",
    },
    3: {
        "label": "Tier 3 (custom build)",
        "build_time": "3+ weeks",
        "customization": "Custom architecture, heavy discovery",
        "retainer": "Partnership",
    },
}

RETAINER_THRESHOLDS = {
    "Starter": (0, 5000),
    "Growth": (5000, 15000),
    "Partnership": (15000, None),
}


def slugify(name: str) -> str:
    """Convert an agent display name to a kebab-case filename slug."""
    out = []
    prev_dash = False
    for ch in name.lower():
        if ch.isalnum():
            out.append(ch)
            prev_dash = False
        elif not prev_dash:
            out.append("-")
            prev_dash = True
    return "".join(out).strip("-")
