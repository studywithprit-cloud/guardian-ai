"""Read-only public simulation. No wallet, database, or transaction routes."""
from dataclasses import asdict

from fastapi import FastAPI, HTTPException, Request

from services.market_data import get_market_snapshot
from services.reputation_engine import ReputationEngine
from services.risk_engine import RiskConfig, RiskEngine
from services.sandbox_simulator import SandboxSimulator

app = FastAPI(title="Guardian AI dashboard")
config = RiskConfig()
engine = RiskEngine(config)
engine.initialize(10000)
sandbox = SandboxSimulator(starting_capital=10000)
reputation = ReputationEngine(agent_id=1, agent_address="unconfigured")


@app.middleware("http")
async def normalize_path(request: Request, call_next):
    path = request.scope["path"]
    if path.startswith("/api/"):
        request.scope["path"] = path[4:]
    return await call_next(request)


@app.get("/health")
def health():
    return {"status": "ok", "mode": "read-only", "agent": None}


@app.get("/risk-status")
def risk_status():
    return {"risk_engine": engine.get_status(), "sandbox": sandbox.get_stats(), "config": asdict(config)}


@app.get("/logs")
def logs():
    return {"total": 0, "approved": 0, "rejected": 0, "artifacts": []}


@app.get("/reputation")
def reputation_status():
    return reputation.to_dict()


@app.get("/price")
def price():
    snapshot = get_market_snapshot("BTC")
    return {"btc_price": snapshot["price"] or 0, **snapshot}


@app.post("/{path:path}")
def reject_write(path: str):
    raise HTTPException(403, "This dashboard is read-only.")
