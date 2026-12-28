"""Vercel Python function entry point for the FastAPI application."""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
sys.path.insert(0, str(BACKEND))

# Vercel function filesystems are ephemeral; local runs keep data in backend/data.
if os.getenv("VERCEL"):
    os.environ.setdefault("GUARDIAN_DB_PATH", "/tmp/guardianai.db")

# Keep the public dashboard usable without creating a signing identity.
if os.getenv("VERCEL") and not (os.getenv("AGENT_PRIVATE_KEY") or os.getenv("AGENT_PRIVATE_KEY_FILE")):
    from dashboard_api import app
else:
    from main import app
