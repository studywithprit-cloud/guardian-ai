# Guardian AI

Explore how a risk engine screens a proposed trade before a contract accepts a signed instruction. The project combines a dashboard, a FastAPI service and a Solidity risk router.

**FastAPI · Python · Solidity · Hardhat**

## How it works

The API evaluates risk limits and records decisions. The Solidity router checks agent registration and signed intents. Its tests cover replay protection, inactive agents and signatures intended for another router.

![Guardian AI service boundaries and risk checks](docs/architecture.svg)

## Run the local test suites

Use Python in an isolated environment and Node.js with npm. The commands below run local tests. They do not require a funded wallet.

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q tests
npm ci
npm run contracts:test
```

## What the tests cover

| Layer | Example behavior |
|---|---|
| Python services | Risk validation, rate limiting and configuration checks |
| RiskRouter | Valid registered agents, replay rejection and router domain separation |
| SmokeToken | Local test balances with explicit decimal precision |

The local contract tests run on Hardhat. No public network deployment is needed.

## What to check

Read the router tests in [RiskRouter.test.js](contracts/test/RiskRouter.test.js). Compare the accepted intent with the replay attempt and the different-router case.

## Scope and limitations

Keep wallets and exchange accounts disconnected. Use `AGENT_MODE=MANUAL` for local API work. Review [contract assumptions](contracts/SECURITY_REVIEW.md) and [deployment notes](DEPLOYMENT.md) before any testnet work. No independent contract audit is claimed.

## Local dashboard

Start the API and frontend in separate PowerShell windows with the Python environment active. Use test data only.

```powershell
$env:AGENT_MODE = "MANUAL"
python -m uvicorn main:app --app-dir backend --host 127.0.0.1 --port 8000
```

In a second terminal, start at the repository root.

```powershell
python -m http.server 3000 --bind 127.0.0.1 --directory frontend
```

Open the [dashboard](http://localhost:3000/dashboard.html) and [API reference](http://127.0.0.1:8000/docs).
