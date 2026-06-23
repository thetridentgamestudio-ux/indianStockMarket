# BullBazaar Alpha

Monorepo for the BullBazaar Alpha Indian stock-market intelligence SaaS.

## Apps

- `apps/web` - static frontend ready for Vercel.
- `apps/api` - FastAPI backend skeleton ready for Railway.

## Frontend Features

- Daily AI stock score positioning for Indian markets.
- Track record and walk-forward backtest section.
- Public SHA-256 prediction audit log concept.
- Honest "what it is / what it is not" expectation setting.
- Sector rotation heatmap.
- Results and event calendar.
- Promoter and pledge radar.
- Risk management and position sizing tools.
- Paper trading leaderboard.
- Options crowding and expiry pressure monitor.
- SEBI-aware Algo Passport.
- Pricing and FAQ sections.

## Backend API Skeleton

- `GET /health`
- `GET /v1/scores`
- `GET /v1/audit/latest`

## Local Development

Frontend:

```bash
cd apps/web
npm run dev
```

Backend:

```bash
cd apps/api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Deployment

Recommended topology:

- Frontend: Vercel, root directory `apps/web`.
- Backend: Railway, root directory `apps/api`.
- Database: Railway Postgres.
- DNS/CDN: Cloudflare.

See [docs/deployment.md](docs/deployment.md).
