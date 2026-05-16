"""Sync GitHub repo + release state into the directory index.

Reads GITHUB_TOKEN and GITHUB_OWNER from .env (or the process env). Lists every
repo the token can see for that owner, fetches the latest release of each, and
returns a structured map merged into the directory index.

Status flip rule (mirrors AGENT.md):
    - card status Roadmap, no repo            -> github_status = not_started
    - card status Built/In Build, no repo     -> github_status = missing (anomaly)
    - repo exists, no GitHub release          -> github_status = in_build
    - repo exists, has GitHub release         -> github_status = live

Usage:
    python execution/github_sync.py            # human-readable summary
    python execution/github_sync.py --json     # raw fetched state to stdout
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config import AGENT_ROOT  # noqa: E402


GITHUB_API = "https://api.github.com"


def load_env(path: Path) -> None:
    """Load `KEY=VALUE` pairs from a .env file into os.environ.

    Lines starting with `#` and blank lines are ignored. Existing environment
    variables are not overwritten so real shell exports always win.
    """
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, _, val = line.partition("=")
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = val


def _request(url: str, token: str) -> tuple[dict | list, dict]:
    req = urllib.request.Request(url)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "dobotai-directory-agent")
    with urllib.request.urlopen(req, timeout=15) as resp:
        body = json.loads(resp.read().decode("utf-8"))
        headers = dict(resp.headers)
    return body, headers


def _next_link(link_header: str) -> str | None:
    if not link_header:
        return None
    for part in link_header.split(","):
        seg = part.strip()
        if 'rel="next"' in seg:
            start = seg.find("<")
            end = seg.find(">")
            if start != -1 and end != -1:
                return seg[start + 1:end]
    return None


def list_repos(owner: str, token: str) -> list[dict]:
    """Return every repo the authenticated user owns, filtered to `owner`.

    Uses /user/repos so we see private repos too. Filters to owner.login to
    avoid grabbing repos from other accounts the token might collaborate on.
    """
    repos: list[dict] = []
    url = f"{GITHUB_API}/user/repos?affiliation=owner&per_page=100&sort=updated"
    while url:
        body, headers = _request(url, token)
        if isinstance(body, list):
            for r in body:
                if r.get("owner", {}).get("login", "").lower() == owner.lower():
                    repos.append(r)
        url = _next_link(headers.get("Link", ""))
    return repos


def latest_release(owner: str, repo: str, token: str) -> dict | None:
    url = f"{GITHUB_API}/repos/{owner}/{repo}/releases/latest"
    try:
        body, _ = _request(url, token)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    return body if isinstance(body, dict) else None


def derive_status(card_status: str, repo_exists: bool, has_release: bool) -> str:
    if not repo_exists:
        return "not_started" if card_status == "Roadmap" else "missing"
    if has_release:
        return "live"
    return "in_build"


def fetch_github_state(owner: str, token: str) -> dict[str, dict]:
    state: dict[str, dict] = {}
    for repo in list_repos(owner, token):
        slug = repo["name"]
        rel = latest_release(owner, slug, token)
        state[slug] = {
            "repo_url": repo["html_url"],
            "repo_exists": True,
            "private": repo.get("private", False),
            "default_branch": repo.get("default_branch"),
            "pushed_at": repo.get("pushed_at"),
            "latest_release_tag": rel["tag_name"] if rel else None,
            "latest_release_date": rel["published_at"] if rel else None,
            "latest_release_url": rel["html_url"] if rel else None,
        }
    return state


def enrich_index(index: dict, gh_state: dict[str, dict], owner: str) -> dict:
    """Merge GitHub state into each agent in the index and roll up totals.

    Slug matching is case-insensitive so a card `content-repurpose-agent` joins
    to a repo named `Content-Repurpose-Agent`. The original-cased repo name is
    preserved for orphan reporting.
    """
    gh_lower = {k.lower(): (k, v) for k, v in gh_state.items()}
    matched_keys: set[str] = set()
    for agent in index.get("agents", []):
        slug_lower = agent["slug"].lower()
        hit = gh_lower.get(slug_lower)
        if hit:
            orig_name, gh = hit
            matched_keys.add(slug_lower)
            agent["github"] = {
                **gh,
                "github_status": derive_status(
                    agent["status"], True, gh["latest_release_tag"] is not None
                ),
            }
        else:
            agent["github"] = {
                "repo_url": None,
                "repo_exists": False,
                "latest_release_tag": None,
                "latest_release_date": None,
                "github_status": derive_status(agent["status"], False, False),
            }

    # Surface repos on GitHub that have no matching directory card (original casing preserved).
    orphan_repos = sorted(orig for low, (orig, _) in gh_lower.items() if low not in matched_keys)

    by_github_status: dict[str, int] = {}
    for a in index["agents"]:
        s = a["github"]["github_status"]
        by_github_status[s] = by_github_status.get(s, 0) + 1

    index["github_owner"] = owner
    index["by_github_status"] = by_github_status
    index["orphan_repos"] = orphan_repos
    return index


class CredsError(RuntimeError):
    """Raised when GITHUB_TOKEN or GITHUB_OWNER is missing or unset."""


def load_creds() -> tuple[str, str]:
    load_env(AGENT_ROOT / ".env")
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    owner = os.environ.get("GITHUB_OWNER", "").strip()
    if not token or token in {"ghp_replace_me", "replace_me"}:
        raise CredsError("GITHUB_TOKEN not set in .env or environment")
    if not owner or owner == "replace_me":
        raise CredsError("GITHUB_OWNER not set in .env or environment")
    return owner, token


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--json", action="store_true", help="Emit fetched state as JSON to stdout")
    args = p.parse_args()

    try:
        owner, token = load_creds()
    except CredsError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    try:
        state = fetch_github_state(owner, token)
    except urllib.error.HTTPError as e:
        print(f"ERROR: GitHub API returned {e.code} {e.reason}", file=sys.stderr)
        if e.code == 401:
            print("  -> Token rejected. Check that GITHUB_TOKEN in .env is valid and not expired.", file=sys.stderr)
        elif e.code == 403:
            print("  -> Forbidden. Check the PAT scopes (Contents + Metadata, read-only).", file=sys.stderr)
        elif e.code == 404:
            print(f"  -> Owner '{owner}' not found or no accessible repos.", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(state, indent=2))
        return 0

    print(f"Found {len(state)} repos on github.com/{owner}")
    if not state:
        print("  (none yet — create a repo on this account and re-run)")
        return 0
    for slug, info in sorted(state.items()):
        tag = info["latest_release_tag"] or "(no releases)"
        priv = " [private]" if info.get("private") else ""
        print(f"  {slug:<40} {tag}{priv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
