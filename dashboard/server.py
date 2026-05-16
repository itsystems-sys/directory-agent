"""FastAPI server for the DobotAI Directory dashboard.

Serves the static dashboard at /directory/, exposes /directory/api/data with
the latest catalog state, and runs a background scheduler that refreshes the
GitHub-synced index every hour. The root path is reserved for future sibling
tools on itsystems.dobotai.com (audit, clients, etc.).

Run locally (from the directory_agent/ folder):
    uvicorn dashboard.server:app --reload --port 8000

Run in production (Railway uses Procfile):
    uvicorn dashboard.server:app --host 0.0.0.0 --port $PORT
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import sys
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path

from apscheduler.schedulers.background import BackgroundScheduler
from fastapi import APIRouter, FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config import INDEX_FILE, STATE_DIR  # noqa: E402
from execution.directory_agent_index import build_index  # noqa: E402
from execution.github_sync import (  # noqa: E402
    CredsError,
    enrich_index,
    fetch_github_state,
    load_creds,
)


STATIC_DIR = Path(__file__).resolve().parent / "static"


def refresh_index() -> dict:
    """Rebuild the index from cards + sync with GitHub. Safe to call repeatedly."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    index = build_index()
    try:
        owner, token = load_creds()
        gh_state = fetch_github_state(owner, token)
        index = enrich_index(index, gh_state, owner)
    except CredsError as e:
        index["github_sync_error"] = f"creds: {e}"
    except Exception as e:
        index["github_sync_error"] = f"{type(e).__name__}: {e}"
    index["refreshed_at"] = datetime.now(timezone.utc).isoformat()
    INDEX_FILE.write_text(json.dumps(index, indent=2), encoding="utf-8")
    return index


scheduler = BackgroundScheduler(daemon=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    refresh_index()
    scheduler.add_job(refresh_index, "interval", hours=1, id="hourly_sync", replace_existing=True)
    scheduler.start()
    try:
        yield
    finally:
        scheduler.shutdown(wait=False)


app = FastAPI(title="DobotAI itsystems", lifespan=lifespan)

# Mounted under /directory so sibling tools (audit, clients, etc.) can live at
# their own paths on itsystems.dobotai.com.
directory = APIRouter(prefix="/directory")


@directory.get("/api/data")
def get_data() -> JSONResponse:
    if not INDEX_FILE.exists():
        return JSONResponse({"error": "index not yet generated"}, status_code=503)
    return JSONResponse(json.loads(INDEX_FILE.read_text(encoding="utf-8")))


@directory.get("/api/refresh")
def trigger_refresh() -> JSONResponse:
    index = refresh_index()
    return JSONResponse({
        "status": "ok",
        "refreshed_at": index["refreshed_at"],
        "github_sync_error": index.get("github_sync_error"),
    })


@directory.post("/api/refresh")
async def webhook_refresh(request: Request) -> JSONResponse:
    secret = os.environ.get("GITHUB_WEBHOOK_SECRET")
    if not secret:
        return JSONResponse(
            {"error": "webhook not configured: set GITHUB_WEBHOOK_SECRET"},
            status_code=503,
        )
    body = await request.body()
    sig_header = request.headers.get("X-Hub-Signature-256", "")
    expected = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, sig_header):
        return JSONResponse({"error": "invalid signature"}, status_code=401)
    event = request.headers.get("X-GitHub-Event", "")
    if event != "push":
        return JSONResponse({"ignored": event or "unknown"})
    index = refresh_index()
    return JSONResponse({
        "status": "ok",
        "refreshed_at": index["refreshed_at"],
        "github_sync_error": index.get("github_sync_error"),
    })


@directory.get("/api/healthz")
def healthz() -> JSONResponse:
    return JSONResponse({"ok": True})


app.include_router(directory)
app.mount("/directory", StaticFiles(directory=str(STATIC_DIR), html=True), name="dashboard")
